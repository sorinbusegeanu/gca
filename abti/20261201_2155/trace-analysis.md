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
Value: `{"aggregate": 0.08635920505290513, "errors": [], "expected_aggregate": 0.08635920505290513}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.0-corrected"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.0"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 36718, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 9182, "instrumentation_overhead_s": 0.28568110238120425, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 58501331, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9452, "instrumentation_overhead_s": 0.27826286015624646, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 55632020, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9447, "instrumentation_overhead_s": 0.29712711795582436, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 60787865, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 8633, "instrumentation_overhead_s": 0.18263135866436642, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 44193639, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5931, "mean_s": 0.06836076176024279, "p95_s": 0.117901, "threshold_s": 0.5}`
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `f48157855323499b8fbd0142cfd97ca1` at `1.3002s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5931, "mean_s": 0.04573169887034227, "p95_s": 0.065949, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4852, "mean_s": 0.20290538490350252, "p95_s": 0.21653902900288813, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 65 decision boundaries were missed.
Value: `65`
Evidence: `episodes/20261201_2155_r01_asteroid_capitalist/trace.jsonl` event `c7701dbef0424e958dc9d5dc0d369c0a` at `163.40276772799552s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `22ce91f4f6b24054804ac1df53825c72` at `1.4006016769999405s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `329ccfc506164eb9b4122a618fd87ce4` at `4.400792809006816s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `e2b5f6e6a95b42c5aa47f18802ce0d2a` at `10.60084802700294s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `3ac550b9f107412c8c65a417dfb1956b` at `11.600711000006413s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `934489d3406c4c9c997d3a75ef1a54ec` at `16.600806873000693s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `ab0d36bb544d4d12843e75f1d68b7fde` at `17.610021946005872s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `12c4246ce03c4135bdecfcf1a388efc8` at `19.201380536003853s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `dfa2882e9a8b4419935a62b0223ff6c7` at `20.60173948600277s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `ec0df4d11ac149b3b6502fd7500b7632` at `21.201074552001955s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `4723f12ad0574b9d8f489f26f75f590a` at `22.603073752005002s`.
Evidence: `episodes/20261201_2155_r01_cavebots/trace.jsonl` event `25eda2e960914115881dee7654a2c0cd` at `25.80096581300313s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 8, "parse_failures": 0}`
Evidence: `episodes/20261201_2155_r01_asteroid_capitalist/trace.jsonl` event `7d2d479a565d4502b7b7ca11f6d6b431` at `300.58260768799664s`.
Evidence: `episodes/20261201_2155_r01_blarglike/trace.jsonl` event `637cbdaafa8848b0be72b01309088569` at `300.4565013140018s`.
Evidence: `episodes/20261201_2155_r01_blarglike/trace.jsonl` event `52ed960c98f546bbbb8c86aa762edd85` at `300.45655079700373s`.
Evidence: `episodes/20261201_2155_r01_blarglike/trace.jsonl` event `61eed883f0ea46c98e92b1db7d0cda44` at `300.4565752330018s`.
Evidence: `episodes/20261201_2155_r01_blarglike/trace.jsonl` event `0da27ea4745c4f408c44e2836e9a0ba6` at `300.4565992380012s`.
Evidence: `episodes/20261201_2155_r01_off_line/trace.jsonl` event `4f6cb6cae71a4d87b5cd73eece1f1bf2` at `300.33276581300015s`.
Evidence: `episodes/20261201_2155_r01_off_line/trace.jsonl` event `df40d5fa6c1f47d6a86dc07048658659` at `300.3327852200018s`.
Evidence: `episodes/20261201_2155_r01_off_line/trace.jsonl` event `80c05cb0b442416ea31c422ac9347ebd` at `300.33280402499804s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 37, "requests": 49, "responses": 49, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1498, "lifecycle_samples": 1498, "recovery": {"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 2, "failed_lifecycle_dispatches": 11, "ownership_timeouts": 3, "recovery_exhaustions": 2, "recovery_failures": 2, "recovery_program_attempts": 2, "restart_attempts": 2, "start_attempts": 0, "successful_transitions": 0, "transitions": 24}}, "cavebots": {"decision_count": 1435, "lifecycle_samples": 1435, "recovery": {"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 1, "restart_attempts": 1, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 6, "recovery_exhaustions": 2, "recovery_failures": 2, "recovery_program_attempts": 1, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0, "transitions": 6}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 989, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1298, "effective_actions": 989, "physical_inputs": 2902, "selected_decisions": 1498}, "blarglike": {"completed_actions": 1447, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 49, "dispatched_actions": 1463, "effective_actions": 1447, "physical_inputs": 2926, "selected_decisions": 1459}, "cavebots": {"completed_actions": 799, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1434, "cpu_suppressed_by_lifecycle": 8, "dispatched_actions": 1245, "effective_actions": 799, "physical_inputs": 3324, "selected_decisions": 1427}, "off_line": {"completed_actions": 843, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 13, "dispatched_actions": 843, "effective_actions": 843, "physical_inputs": 2688, "selected_decisions": 1485}}`

## Codex Investigation

Configuration validity is reported as valid and both V8.0-corrected and V8.0 references are marked compatible, so both are controlled comparisons. The V8.1 aggregate is 0.086359, down 0.038369 from V8.0-corrected and 0.063701 from V8.0. Scores are preserved as recorded. By game versus V8.0-corrected: Asteroid Capitalist regressed from 0.111111 to 0.052083; Cavebots regressed from 0.371667 to 0.275; Blarglike improved from 0.003330 to 0.005549; Off Line matched at 0.012804. The V8.0 comparison shows the same regression pattern for Asteroid Capitalist and Cavebots, with higher Blarglike and Off Line scores. R-01, R-04, and R-06 warnings are addressed in issues V81-04, V81-02, and V81-01. No failed checks are present in the supplied check list. R-11 and R-12 pass; their lifecycle recovery counters and action accounting do not establish a separate defect by themselves. The supplied R-09/R-10 starvation checks pass. Evaluator score events are diagnostic only and were not gameplay-agent inputs. Representative screenshots were visually inspected; recordings were not reviewed frame by frame. The inspected Off Line title screen at observation 972, together with the supplied model response describing the unchanged start prompt and input records showing continued arrow-key actions, suggests a start-control mismatch, but one screenshot window is insufficient to establish its cause or whether gameplay was active elsewhere in the episode.

## Investigation status: Limited

- I directly sampled V8.1 traces, observations, inputs, model requests/responses, evaluator score events, and screenshots for all four games. I did not inspect the video recordings frame by frame.
- I read bounded trace and model-response samples and score progression from both historical references for all four games, but did not inspect their screenshots or recordings. The historical comparison is therefore based on the recorded scores and trace evidence, not visual replay.
- The supplied ABTI warning evidence is bounded: R-04 lists 12 example events, not every one of the 65 missed boundaries. I did not establish a single cause for every missed tick or every failed inference request.
- Only bounded event windows and representative screenshots were inspected; this does not establish full-episode causal attribution for game strategy.

## Analysis quality and limits

Read-only inspection only; no gameplay was launched and no source or artifact was modified. Inspected all four V8.1 game directories and bounded trace windows, representative screenshot images, observation/input samples, model request/response samples, and evaluator score progression. Both references were directly read for bounded trace, model response, and evaluator-score samples for all games. Their images/recordings were not visually reviewed, limiting replay-based attribution. Findings separate recorded facts from hypotheses; the 8 failed requests and 65 missed boundaries are reported from supplied checks, and no single cause is assigned to all occurrences.
