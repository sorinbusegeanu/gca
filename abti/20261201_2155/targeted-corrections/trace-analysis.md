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
Value: `{"attribution": [{"clock": "reconstructed_from_dispatch", "event_id": "c7701dbef0424e958dc9d5dc0d369c0a", "game": "asteroid_capitalist", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "22ce91f4f6b24054804ac1df53825c72", "game": "cavebots", "missed": 5, "observation_id": null, "phase_overlap": {"startup_capture": 5}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "329ccfc506164eb9b4122a618fd87ce4", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "e2b5f6e6a95b42c5aa47f18802ce0d2a", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "3ac550b9f107412c8c65a417dfb1956b", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "934489d3406c4c9c997d3a75ef1a54ec", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "ab0d36bb544d4d12843e75f1d68b7fde", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "12c4246ce03c4135bdecfcf1a388efc8", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "dfa2882e9a8b4419935a62b0223ff6c7", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "ec0df4d11ac149b3b6502fd7500b7632", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "4723f12ad0574b9d8f489f26f75f590a", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "25eda2e960914115881dee7654a2c0cd", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "5450df992c994fe088bdc5bc1222504b", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "910b7095b67c4e96941704dd2eb4934d", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "3164d486b7d442d8aa75ec562e82fd0e", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "44e7531ef59546af8c935b04a824cd9f", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "24d1fe429ff8483c8b1c555e32148ac9", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "72150ddcde9a4b44a3fca066c8f4eeb3", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"unresolved": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "dc7da733a34a45a99f7754d8e9ea4a78", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "fe0a9b9bfbf5431999157e3e961bcaa4", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "a8430d0555804f86b89f5ede6539a37f", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "8a4bbf0efa3e474ba50562370f1da989", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "07a5afd061214d61afdc60ca1b9694a9", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "b061b93134e34bbe859e5466272d2cb3", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "54e14f1d30734de1923787c0f4196a93", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "8988cb94cb344e65b10f8c9bdc644c30", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "b34e329bdb9b4714a2d1cf3d46f3cdb6", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "3f8b631f90084661acb6026de2860787", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "82fa47cab1a2440db23b1519800256c1", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "acc6667dacbc4fbdad614856fea69579", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "3716df7d614144b0918b01bcc6a32eb1", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "4cea481caee14868abe31c41970ba167", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "4d0db5d17f424ce4b85c24a97844eae0", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "f46401c4325e464094bbe0c63db42310", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "9da12631c4a347719333beb302f55284", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "49b8c868aedb42dcba14b48ef808f4ac", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "8c480fd5c8c24fdb824ec9bd5f48050f", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "8da839553572494f986768a680b733c3", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "b0e6324897444faf96cea1204c64e54c", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "1b5c743464df4fab885266a8b6c2a144", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "121b92a8fc4e4720aed0c408af155587", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "b4e2350bb59b40c4a6bac7fa6205c6ab", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "8bfb14175cf24bf880af98f4de84ae3b", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "28c37d6aaa2642a0a287bf84a06c39c0", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "546cb1cddcbb48c7a734b74508266ab0", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "db7080ab964544e4991bb2dba85c139c", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "fa880a5c21194ca1ba8d0726ea53e103", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "a927c7d6f7004713b6089ded75654095", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "325792b1174a43528f8798bb879fc9fd", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "845e503f1b7640d295a15a695e553972", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "58744aed897249adaa869fbd15ebf9ed", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "21f34fcc4f034d13a4f1851c4d8b4ffe", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "6b801f3855044c73a6f8087f2fdcc79f", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "071024bc74fc470d9f0e6e8256d6eff3", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "9fea38b77caf4ca88ebf41ed59ec791e", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "6d891630cbd24b57939ade09d31d2be3", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "f231d773333d4ff28f6b3173042567f5", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "8b95d66c72934f158b71f71b7b983154", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "142c0ee47dba4d8bac58356f88974e61", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "7475b17db7b6445f8e4efd7677e6dbf0", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}, {"clock": "reconstructed_from_dispatch", "event_id": "3bd40fbecc7f4884adec87534925e68b", "game": "cavebots", "missed": 1, "observation_id": null, "phase_overlap": {"decision": 1}, "previous_observation_id": null}], "count": 65}`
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
Value: `{"failed_requests": 1, "parse_failures": 7}`
Evidence: `episodes/20261201_2155_r01_off_line/trace.jsonl` event `df40d5fa6c1f47d6a86dc07048658659` at `300.3327852200018s`.
Evidence: `episodes/20261201_2155_r01_asteroid_capitalist/trace.jsonl` event `7d2d479a565d4502b7b7ca11f6d6b431` at `300.58260768799664s`.
Evidence: `episodes/20261201_2155_r01_blarglike/trace.jsonl` event `637cbdaafa8848b0be72b01309088569` at `300.4565013140018s`.
Evidence: `episodes/20261201_2155_r01_blarglike/trace.jsonl` event `52ed960c98f546bbbb8c86aa762edd85` at `300.45655079700373s`.
Evidence: `episodes/20261201_2155_r01_blarglike/trace.jsonl` event `61eed883f0ea46c98e92b1db7d0cda44` at `300.4565752330018s`.
Evidence: `episodes/20261201_2155_r01_blarglike/trace.jsonl` event `0da27ea4745c4f408c44e2836e9a0ba6` at `300.4565992380012s`.
Evidence: `episodes/20261201_2155_r01_off_line/trace.jsonl` event `4f6cb6cae71a4d87b5cd73eece1f1bf2` at `300.33276581300015s`.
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

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5931 of 5931 eligible samples. 0 violated the rule.
Value: `{"eligible": 5931, "verified": 5931}`

### F5-03 — Proposal freshness: INSUFFICIENT_EVIDENCE
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 0 of 44 eligible samples. 0 violated the rule.
Value: `{"eligible": 44, "verified": 0}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 13 of 13 eligible samples. 0 violated the rule.
Value: `{"eligible": 13, "verified": 13}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2499 of 2499 eligible samples. 0 violated the rule.
Value: `{"eligible": 2499, "verified": 2499}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 5}`

### M-05 — Inference latency outliers: WARNING
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 44, "games": {"asteroid_capitalist": {"count": 11, "median_s": 25.23676, "p95_s": 48.805673}, "blarglike": {"count": 12, "median_s": 23.685197000000002, "p95_s": 25.993435}, "cavebots": {"count": 11, "median_s": 25.838153, "p95_s": 34.441054}, "off_line": {"count": 11, "median_s": 20.554157, "p95_s": 89.96026151999831}}, "outliers": 1, "threshold_s": null}`
Evidence: `episodes/20261201_2155_r01_off_line/trace.jsonl` event `73a41ee762a54bcea9ca46caa790dd3b` at `20.826906541005883s`.

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 5931, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261201_2155_r01_asteroid_capitalist": 75.50791320700228, "20261201_2155_r01_blarglike": 44.33159495800646, "20261201_2155_r01_cavebots": 139.6029534390036, "20261201_2155_r01_off_line": 152.75742923800135}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.5.
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6244, "observed_s": 299.6244}, "blarglike": {"fraction": 0.7258897719909722, "lifecycle_s": 299.5627, "observed_s": 217.4495}, "cavebots": {"fraction": 1.0, "lifecycle_s": 298.59499999999997, "observed_s": 298.59499999999997}, "off_line": {"fraction": 0.004015225076581013, "lifecycle_s": 299.58469999999994, "observed_s": 1.2028999999999996}}`

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.25.
Value: `{"asteroid_capitalist": {"attempts": 0, "fraction": 0.0, "lifecycle_s": 299.6244, "observed_s": 0, "successful_transitions": 0}, "blarglike": {"attempts": 2, "fraction": 0.15356885219688565, "lifecycle_s": 299.5627, "observed_s": 46.0035, "success_fraction": 0.0, "successful_transitions": 0}, "cavebots": {"attempts": 1, "fraction": 0.0, "lifecycle_s": 298.59499999999997, "observed_s": 0, "success_fraction": 0.0, "successful_transitions": 0}, "off_line": {"attempts": 1, "fraction": 0.9746365552045883, "lifecycle_s": 299.58469999999994, "observed_s": 291.98619999999994, "success_fraction": 0.0, "successful_transitions": 0}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: WARNING
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261201_2155_r01_asteroid_capitalist": 75.50791320700228, "20261201_2155_r01_blarglike": 44.33159495800646, "20261201_2155_r01_cavebots": 139.6029534390036, "20261201_2155_r01_off_line": 152.75742923800135}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | PASS |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Covered | F2-01 | PASS |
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
| F6-03 | Macro timing and execution horizon | Partial | F6-03 | PASS |
| F6-04 | Macro activation and rejection reasons | Partial | F6-04 | PASS |
| F6-05 | Macro completion and interruption consistency | Partial | R-07 | PASS |
| F6-06 | Generated-controller source validation | Unimplemented | — | — |
| F6-07 | Generated-controller activation and initialization | Unimplemented | — | — |
| F6-08 | Controller action validity and applicability | Unimplemented | — | — |
| F6-09 | Controller failure, termination and fallback | Unimplemented | — | — |
| F6-10 | Actual controller utilization and gameplay contribution | Unimplemented | — | — |
| F7-01 | Decision cadence against the 200 ms target | Partial | R-04 | WARNING |
| F7-02 | Missed decision boundaries and scheduling gaps | Covered | R-04 | WARNING |
| F7-03 | Screenshot capture latency | Covered | R-01 | WARNING |
| F7-04 | Decision computation latency | Covered | R-02 | PASS |
| F7-05 | Observation-to-action latency | Covered | R-03 | PASS |
| F7-06 | Exclusive execution ownership | Partial | R-08 | PASS |
| F7-07 | Intended versus dispatched input consistency | Partial | F7-07 | PASS |
| F7-08 | Execution completion and cancellation | Partial | R-07 | PASS |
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
| F9-04 | Penalty applicability and contextual consistency | Missing evidence | F9-04 | INSUFFICIENT_EVIDENCE |
| F9-05 | Penalty effectiveness against objective progress | Unimplemented | — | — |
| F9-06 | Exploration and exploitation balance | Unimplemented | — | — |
| F9-07 | Utilization of successful actions and strategies | Unimplemented | — | — |
| F9-08 | Behavioural improvement over the episode | Unimplemented | — | — |
| M-01 | Model request and response completeness | Partial | R-07 | PASS |
| M-02 | Response contract and schema validity | Partial | R-06 | WARNING |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Partial | R-06 | WARNING |
| M-05 | Inference latency and latency outliers | Covered | M-05 | WARNING |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | PASS |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | PASS |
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


