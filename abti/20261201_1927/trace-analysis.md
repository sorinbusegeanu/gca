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
Value: `{"aggregate": 0.12472787720730147, "errors": [], "expected_aggregate": 0.12472787720730147}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.0"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 39282, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 9118, "instrumentation_overhead_s": 0.283844290250272, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 57690811, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9597, "instrumentation_overhead_s": 0.27579024823353393, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 55842815, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9741, "instrumentation_overhead_s": 0.31103897590219276, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 59775371, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 10822, "instrumentation_overhead_s": 0.1982676258776337, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 51265452, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5983, "mean_s": 0.06877374360688618, "p95_s": 0.121518, "threshold_s": 0.5}`
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `2ba98f57d3194d87878ba3b4c0198cb7` at `1.306s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5983, "mean_s": 0.030563636469998327, "p95_s": 0.043052, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5348, "mean_s": 0.20084978241380966, "p95_s": 0.21338117300183512, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 13 decision boundaries were missed.
Value: `13`
Evidence: `episodes/20261201_1927_r01_blarglike/trace.jsonl` event `16605920acd34908bbb4e078556b23f5` at `187.20110486700287s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `236ed13707034d6b984f4fde0f78ef91` at `1.4007701739974436s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `af5551dc17574a7ab92ba2dc1a095677` at `90.80464831499557s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `1a573acdaa0449d98333c71322471896` at `129.23353077299544s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `7bb82ed919354aec98225ee8bf235a20` at `148.20194991799508s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `e855b6984c6741a585ddf65a5573c9be` at `158.00053774199478s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `e354a0a2492a46d4af2c0c9b4d1c8edc` at `263.41660420900007s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `4a98451e326743afbfc289f07dc08d86` at `296.01869920199533s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `5467c4f4f5ec40f2950484e80b4b9202` at `297.2020115529958s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 3, "parse_failures": 0}`
Evidence: `episodes/20261201_1927_r01_asteroid_capitalist/trace.jsonl` event `06c35f30dd5743afb77f9397c329b165` at `300.5854972669986s`.
Evidence: `episodes/20261201_1927_r01_blarglike/trace.jsonl` event `4d98ac5bc46a4ad38f35cb643416dcb2` at `300.4395864479957s`.
Evidence: `episodes/20261201_1927_r01_off_line/trace.jsonl` event `ac71ea1ac96942c4a68b0c9aa78f39ab` at `300.3293477579937s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"proposals": 50, "requests": 57, "responses": 57, "unmatched": 4}`
Evidence: `episodes/20261201_1927_r01_asteroid_capitalist/trace.jsonl` event `4a61233a867945eb9496d80281b69a3c` at `300.5856005309979s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `697ea52f4d7942a9ab4c871ce43dca20` at `300.32187318700016s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `d3611b4404f24f169e9b99ab31b04f97` at `300.32202173499536s`.
Evidence: `episodes/20261201_1927_r01_cavebots/trace.jsonl` event `54b2226ebdac42dfa3968788020cb080` at `300.3220345189984s`.

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input events exist, but explicit ownership/cleanup evidence is incomplete.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

## Codex Investigation

Configuration is valid, all four games have evaluator scores, and the V8.0 reference is marked compatible, so this is a controlled comparison. Aggregate normalized score is 0.124728 versus 0.150060, a decrease of 0.025332. Per-game scores as recorded: asteroid_capitalist 0.111111 versus 0.111111; blarglike 0.003330 versus 0.002220; cavebots 0.371667 versus 0.476667; off_line 0.012804 versus 0.010243. The cavebots decline accounts for the largest negative difference. Confirmed gameplay evidence: cavebots repeatedly shows “can't dig here” after clicks, and off_line enters play after Space but quickly returns to its title screen while the CPU explores rapidly changing arrow combinations. The off_line episode’s first Space was dispatched at 36.203 s; an active gameplay frame follows at 36.625 s and the title screen is back by 38.229 s. Its late screen remains the title. Hypothesis: random direction changes, rather than an input-dispatch failure, contribute to short off_line attempts. Blarglike ends on a mission-success screen and has a modest score improvement; asteroid_capitalist ties the reference. No clear defect was established for those two games. Evaluator scores were treated as diagnostic only.

## Investigation status: Limited

- Inspected bounded trace windows, selected screenshots, inputs, model request/response records, and score progression for all four current episodes and their historical counterparts; did not play the full recordings end to end.
- Evaluator scores are diagnostic-only and were not gameplay observations. One seed and one run per configuration do not establish causality.
- The report records 13 missed decision boundaries, one screenshot latency sample above threshold, three inference failures near episode deadlines, four unmatched lifecycle items, and insufficient explicit input ownership/cleanup evidence.

## Analysis quality and limits

Read-only inspection completed; no source/artifact changes, gameplay, or tests were run. The run reports zero execution errors/timeouts, but 13 missed decision boundaries and the listed lifecycle/ownership warnings remain. Only sampled screenshots were visually inspected; video files were present but not played. Source tree was marked dirty in the captured run metadata.
