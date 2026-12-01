# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.055141378574477165, "errors": [], "expected_aggregate": 0.055141378574477165}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.0-corrected"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.0"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 20149, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 5037, "instrumentation_overhead_s": 0.23775957935140468, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 21236242, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 5064, "instrumentation_overhead_s": 0.22988980133959558, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 27660399, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 4972, "instrumentation_overhead_s": 0.24175059637491358, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 30427639, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 5072, "instrumentation_overhead_s": 0.15979773826984456, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 24536862, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5948, "mean_s": 0.06697212827841291, "p95_s": 0.124933, "threshold_s": 0.5}`
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `f762be01df5e4c2686e071ca76d7b1d3` at `1.3057s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5948, "mean_s": 0.04522639004707465, "p95_s": 0.065968, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 32, "mean_s": 0.2172714068121877, "p95_s": 0.40056146399729187, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 48 decision boundaries were missed.
Value: `48`
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `e60aee2401a744f6baee5a791bd363fa` at `57.04280217499763s`.
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `0db474daee1345c897aad8bb61ea18df` at `77.20066933399357s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `15878c0e417e432a8502ddedf13a682b` at `1.400678648999019s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `60ada1b8955b468f8fdb7c1fec396d5f` at `23.80124081899703s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `f4e295cc531848019e0d480da37e5afc` at `24.801263379995362s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `a1ace3b683bd442589b6340cffff2cb2` at `26.001040540999384s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `abeb71c1d0104d1ab579c3860fb419fa` at `27.20096779499727s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `d971283c06654730868f8e1434aaadd1` at `28.001290160995268s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `ab052e173f924da8a163b44e077f4033` at `29.800476505995903s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `cca9b273796a4a389ca761a8936c502b` at `35.80065761199512s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `e4a7168404a044dd969a54e6c5ef96ba` at `46.60032038600184s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `dd2cefadc4fd4c3bb174ecc3389d5dae` at `54.00072390100104s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 8, "parse_failures": 0}`
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `edaa1d4dc4c94e1e8cc669973bce882a` at `300.5836673189988s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `3fc52a09d56349f09651a8823d2b911e` at `300.32447013300407s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `08b7591a9c2b49c2a03f1daf0caec33e` at `300.3245202770049s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `5a981cf512864303a4ef4be3653c6714` at `300.3245384309994s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `5e6b012f551c4721ae7dfde354ebb53b` at `300.3245577070047s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `365a143f7f4f4f03b60b87b261085fc3` at `300.3245766330001s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `45374739306e4387ae06432f1a8e11d5` at `300.3245957590043s`.
Evidence: `episodes/20261201_2119_r01_off_line/trace.jsonl` event `190552ae57a743dfb16597f2d01b6601` at `300.3246524050046s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"proposals": 42, "requests": 54, "responses": 54, "unmatched": 7}`
Evidence: `episodes/20261201_2119_r01_asteroid_capitalist/trace.jsonl` event `9bb5c8dcf68a402aa89c8417d299777c` at `300.5839429560001s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `c166cde0811443c6b96494f4add6d01e` at `300.315964362002s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `9658fb2d6f6148aa8f76e2e399d4dcea` at `300.3160402950016s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `6e8003f1895949ceb532f6731546a23b` at `300.31607470900053s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `385fac80ce7246c68c9211ebda1732bc` at `300.316170048005s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `cca8f9317b8a44bd8b3bf29453b188c4` at `300.3165395620017s`.
Evidence: `episodes/20261201_2119_r01_cavebots/trace.jsonl` event `193407dae8364e7eae45732ffe9459be` at `300.31656599200505s`.

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input events exist, but explicit ownership/cleanup evidence is incomplete.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

## Codex Investigation

Configuration validity is valid, and both supplied references have compatible=true, so both are controlled comparisons. V8.1 aggregate normalized score is 0.055141, below V8.0-corrected (0.124728) and V8.0 (0.150060). Recorded per-game normalized scores are asteroid_capitalist 0.000000 (both references 0.111111), blarglike 0.000000 (references 0.003330 and 0.002220), cavebots 0.161667 (references 0.371667 and 0.476667), and off_line 0.058899 (references 0.012804 and 0.010243). Preserve the run's recorded raw scores: 0, 1, 97 best for Cavebots (last sample 32), and 46 respectively. Confirmed gameplay-impact finding: action starvation under lifecycle arbitration. Current decisions show CPU actions being proposed but selected_action=null while lifecycle owns input; later frames in Blarglike and Cavebots remain recovery_exhausted with confidence 0.2 and no action, and Asteroid Capitalist remains title with confidence 0.2 despite inspected active-play imagery. Off Line exhausts lifecycle retries and stops issuing Space while the title prompt remains. The current run records only 32 high-level actions across four 300s episodes, versus 5,348 in V8.0-corrected and 5,243 in V8.0. This is consistent with HybridHarness.decide suppressing the CPU plan when lifecycle control is required but no recovery action is available. The exact stale-state classifier path is not proven. Model requests/responses and actual inputs were inspected: strategic responses often took roughly 16–27s; they give useful visual assessments, but the async CPU actions are already suppressed before model guidance can compensate. Evaluator-only score progression confirms the outcomes but was not agent-visible. The score result and comparison do not depend on hidden evaluator state being available to the agent.

## Investigation status: Limited

- I inspected selected saved screenshots and bounded trace windows; I did not decode the video.webm recordings.
- The lifecycle arbitration symptom is confirmed, but the underlying reason the lifecycle state stayed stale or exhausted is not established from these artifacts.
- Evaluator-side scores were used only to diagnose outcomes and were not available to the gameplay agent.

## Analysis quality and limits

Read-only inspection from /home/zodrak/gca; no source or artifact changes and no gameplay run. I read the V8.1 trace, decisions, observations, inputs, actions, model request/response records, evaluator score samples and selected screenshots for all four games. I also read each listed reference's results and per-game traces/action records. Source inspection covered HybridHarness.decide/_schedule, VisualLifecycleManager.observe, AdaptiveExplorer.decide/_select_from_assessment and ABTI trace summarization. Deterministic report notes: one screenshot-latency sample exceeded 0.5s; 48 decision boundaries were missed; model inference/cancellation warnings occurred; execution errors and decision timeouts were zero. These are secondary to the observed lifecycle action starvation. Existing evidence does not prove that the proposed latency reduction will improve scores.
