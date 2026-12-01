# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Benchmark configuration does not match the declared standard/profile.
Value: `[{"actual": null, "expected": "V7.1", "field": "hybrid_config"}, {"actual": "strategic", "expected": "v7.1-coaching", "field": "hybrid_response_mode"}, {"actual": null, "expected": "gca-v7.1-coaching-v1", "field": "response_contract_version"}]`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.11899305555555556, "errors": [], "expected_aggregate": 0.11899305555555556}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "invalid_current_configuration", "compatible": false, "reference": "V7-300s"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 38955, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 9925, "instrumentation_overhead_s": 0.2960300689901487, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 53453242, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9495, "instrumentation_overhead_s": 0.2720147439631546, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 43878004, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9339, "instrumentation_overhead_s": 0.3099833180240239, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 48345424, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 10192, "instrumentation_overhead_s": 0.20084866700926796, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 50091544, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5982, "mean_s": 0.07524670344366433, "p95_s": 0.126619, "threshold_s": 0.5}`
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `f41324d270c54efeb42e690494c60a41` at `1.31s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5982, "mean_s": 0.030758158809762622, "p95_s": 0.043452, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3796, "mean_s": 0.20091, "p95_s": 0.204605, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 14 decision boundaries were missed.
Value: `14`
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `3defabd1357d4bbdb0da9fe73d8c5fc5` at `1.4004427999989275s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `f95ed1c5b7454fea920e55a554f7663e` at `20.000394890999814s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `94a50063b3aa4e3aadc523858fbdd3f2` at `38.60071104999952s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `cda8d26d0a804669896094d90687bab9` at `62.600606680000055s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `c30dd9f1d9534b63b51b26aa5d8d604f` at `65.60114658999919s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `8d9d539737eb421e8ebd8d57359a7d68` at `80.60062305700012s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `1d7799607dc9415fb14442baca98f4bf` at `87.81896777699876s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `3da4c00311a749cc9cbc15fecb6ebeed` at `95.20056357700014s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `d9185a9dd79b41b4acfec84d965bbdfc` at `109.60299256500002s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `ea62012966cd4815ac771883a16231dd` at `276.80044391999945s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 2, "parse_failures": 0}`
Evidence: `episodes/20261201_1331_r01_blarglike/trace.jsonl` event `cb36cfa963a14306a45ac8189d153a10` at `300.4408333089996s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `f8fb050aab034669ac1ea28bd4770e49` at `300.3163573719994s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"proposals": 92, "requests": 98, "responses": 98, "unmatched": 4}`
Evidence: `episodes/20261201_1331_r01_asteroid_capitalist/trace.jsonl` event `40c11f63939a4b67bab725607d716644` at `300.54927349900026s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `1834aef8f878468c8bee68c0e4e4c072` at `300.3166597500003s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `9ec3013ff4bc435b96d30f2fdea25457` at `300.31683991799946s`.
Evidence: `episodes/20261201_1331_r01_cavebots/trace.jsonl` event `a6aa766e86974874a06b64d1b3eb0b95` at `300.31685219099927s`.

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input events exist, but explicit ownership/cleanup evidence is incomplete.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

## Codex Investigation

## Investigation status: Limited

Codex could not directly inspect the original artifact and source files in this environment; treat its game-specific leads and root-cause statements as unverified.

## Confirmed from the supplied benchmark record

The run completed all four 300-second episodes and scored all four, with recorded aggregate `0.118993`. Configuration validity is explicitly **invalid**: `hybrid_config=null`, response mode `strategic` instead of `v7.1-coaching`, and no declared response-contract version. The V7-300s result is therefore contextual only; this run cannot support a controlled version comparison.

Recorded per-game results: Asteroid Capitalist `860` raw / `0.149306` normalized, 606 effective actions, 24 model calls; Blarglike `1` / `0`, 1,498 actions, 26 calls; Cavebots `196` / `0.326667`, 465 actions, 19 calls; Off Line `0` / `0`, 1,227 actions, 29 calls. Aggregate telemetry reports 98 calls, 6,370,268 tokens, zero execution errors and decision timeouts. The supplied checks report valid trace schema, unique IDs and sequence order, and no trace-writer drops or write errors. They also report 14 missed decision boundaries, one screenshot-latency outlier, two inference failures/cancellations, lifecycle reconciliation warnings, and incomplete input ownership evidence.

F1–F9 framing, limited to supplied evidence: F1/F2/F3/F4/F6/F8 have no direct implementation or visual confirmation in this inspection; F5 strategic reasoning ran but the supplied record shows configuration mismatch and no accepted strategic updates; F7 macro execution was enabled but reports zero generated/accepted/completed macros; F9 controller generation was disabled. This indicates limited exercised coverage, not proof that each capability is defective.

## Hypotheses from the supplied summaries, not independently verified

- **Blarglike:** the summary reports 1,499 `press_key` actions, repeated unchanged effects, and model responses that describe a depleted-battery/success overlay while issuing `R`, although `R` is reportedly absent from the candidate set. This suggests a stale or ungrounded strategic interpretation and ineffective action selection (F2/F4/F5/F8). Direct screenshot, prompt/response, and action alignment is needed to confirm.
- **Off Line:** the summary reports repeated unchanged effects and responses that repeatedly describe a title screen and press Space. This suggests failure to recognize or escape a terminal/title state (F2/F4/F8); the trace and images must establish whether the game remained at that screen.
- **Cavebots:** reported repeated ineffective clicks/move orders, camera panning, 14 missed boundaries, and a 1.109-second screenshot outlier suggest perception/control instability or timing disruption (F1/F2/F4/F7). Their contribution and causal order are unverified here.
- **Asteroid Capitalist:** supplied notes mention results-menu restarts and shooting actions. This may indicate a restart loop or weak objective progress (F4/F8), but requires direct trace and screenshot confirmation.

The requested direct review of all traces, screenshots, recordings, prompts/responses, actions/inputs, score progression, functional map, and source functions could not be performed: shell reads failed with `bwrap: loopback: Failed RTM_NEWADDR: Operation not permitted`; the attempted example screenshot path did not exist. The game-specific behaviors above are consequently leads from the handoff summary, not artifact-verified findings.

## Analysis quality and limits

This is a constrained preliminary analysis, not the requested direct artifact investigation. No gameplay ran and no files were modified. The only evidence available was the benchmark record and handoff summary embedded in the conversation; original traces, screenshots, recordings, prompts/responses, action/input logs, score progression, functional map, and source were not readable in this environment. Accordingly, recommendations name source areas only where supplied context supports them, and mark unverified functions and causes explicitly. Scores are preserved as recorded, with no controlled-comparison claim.
