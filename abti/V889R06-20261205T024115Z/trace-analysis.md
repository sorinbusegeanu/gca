# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9-E06", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "V889R06-20261205T024115Z_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.08117964415279556, "errors": [], "expected_aggregate": 0.08117964415279556, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9-E05"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 47628, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 23567851, "dropped": 0, "dropped_essential": 0, "events": 12282, "flush_complete": true, "flush_duration_s": 6.048398790881038e-05, "instrumentation_overhead_s": 0.5504332550917752, "producer_overhead_s": 0.03594364324817434, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 202, "saturation": 0, "serialization_s": 0.35593406116822734, "total_instrumentation_overhead_s": 0.5863768983399495, "trace_bytes": 23567851, "write_errors": 0, "writer_busy_s": 1.2071158267790452, "writer_terminated": true, "written": 12282}, {"bytes_written": 22862871, "dropped": 0, "dropped_essential": 0, "events": 12895, "flush_complete": true, "flush_duration_s": 5.313998553901911e-05, "instrumentation_overhead_s": 0.5124465966946445, "producer_overhead_s": 0.033609961450565606, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 164, "saturation": 0, "serialization_s": 0.34258382342522964, "total_instrumentation_overhead_s": 0.5460565581452101, "trace_bytes": 22862871, "write_errors": 0, "writer_busy_s": 1.0326430153800175, "writer_terminated": true, "written": 12895}, {"bytes_written": 21534805, "dropped": 0, "dropped_essential": 0, "events": 11428, "flush_complete": true, "flush_duration_s": 6.905000191181898e-05, "instrumentation_overhead_s": 0.5271659133140929, "producer_overhead_s": 0.03173282416537404, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 251, "saturation": 0, "serialization_s": 0.36032473953673616, "total_instrumentation_overhead_s": 0.558898737479467, "trace_bytes": 21534805, "write_errors": 0, "writer_busy_s": 1.051916949742008, "writer_terminated": true, "written": 11428}, {"bytes_written": 19878376, "dropped": 0, "dropped_essential": 0, "events": 11019, "flush_complete": true, "flush_duration_s": 4.747003549709916e-05, "instrumentation_overhead_s": 0.40404950943775475, "producer_overhead_s": 0.024824380641803145, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 273, "saturation": 0, "serialization_s": 0.2390395919792354, "total_instrumentation_overhead_s": 0.4288738900795579, "trace_bytes": 19878376, "write_errors": 0, "writer_busy_s": 0.5084604708827101, "writer_terminated": true, "written": 11019}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.054298621247498326, "p95_s": 0.104751, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.007290323048699133, "p95_s": 0.016696, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3833, "mean_s": 0.27008327510833063, "p95_s": 0.31780611467547715, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 9 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 9, "post_episode_parse_failures": 9}`
Evidence: `episodes/V889R06-20261205T024115Z_r01_blarglike/trace.jsonl` event `2a731e5bc69f42a78fe77cd324330e92` at `300.5066842539818s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_cavebots/trace.jsonl` event `af63294369ac4cf395bab6d3217a0841` at `301.59257004596293s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `f38caf8e13f949129319f0c64f80a021` at `300.3772141080117s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `10e1973648e548e99bfb0e662ffb2f1b` at `300.3773117720266s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `938fc8a4dc1b47f792fe125f258ccd4d` at `300.3774081930169s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `266afc219e57460e9492da9182b7efe0` at `300.37750249000965s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `85d50d7e21964d71829b68bc93d14cab` at `300.3775976690231s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `4e6e3878c27644a68a8f6b3932e45295` at `300.3777830679901s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `fc45cff31e254d39a0673c3f89065ec6` at `300.37796043104026s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "d857e6cfe26c46568a1ca93afd75cc96"}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "a9928ee9e354480bb8057d772bc6ae0c"}, {"episode_id": "V889R06-20261205T024115Z_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "014b07c1bc2d46a1843c472f52c6de62"}, {"episode_id": "V889R06-20261205T024115Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "8943381703d148d580857282446df239"}, {"episode_id": "V889R06-20261205T024115Z_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "2272f735ad464ee79c707a6651262dfa"}, {"episode_id": "V889R06-20261205T024115Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "a91711641acd49e9bf5fca887b34e4fd"}, {"episode_id": "V889R06-20261205T024115Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "5edd75a6c3fa46309f470bc7c2dcb5da"}, {"episode_id": "V889R06-20261205T024115Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "7e421b4be69f4665bf77c4005d694314"}, {"episode_id": "V889R06-20261205T024115Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "3db76404d3b8494294eb976ff139e4f4"}, {"episode_id": "V889R06-20261205T024115Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "239affe426474f049a2c0752c644ff63"}, {"episode_id": "V889R06-20261205T024115Z_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "10da6b0129914b8da7d295ae48e43db3"}], "proposals": 106, "requests": 119, "responses": 119, "unmatched": 11}`
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `4d8e1eccf3b44aeda23bdf2b651071b6` at `300.6761052610236s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `985f7989488b4954828608f378decee5` at `300.6761161320028s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_blarglike/trace.jsonl` event `7976e62dcfa349338992db8e7445fec1` at `300.5077325850143s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_cavebots/trace.jsonl` event `d9a3a6c8b02945f4b88e4f5312029877` at `301.59340574697126s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_cavebots/trace.jsonl` event `7988f68752d949fdb7ce4e37302b2b60` at `301.5934160469915s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `0c163deab1be4955a7875dab2cf77d5f` at `300.37838432803983s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `e29bb448ad0947ff81c89806f1bf88f2` at `300.37839566898765s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `c055679532cf4bb4828ebdcea6c3fb8d` at `300.37857081898255s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `b78471c7a28c493ead22d5082e3a3187` at `300.37868951202836s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `d9e4fa721a7d4044b4dc768e9d5f957c` at `300.3787424709881s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `78b77278c096484ea3dedf3a9eb49e62` at `300.37879484001314s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 565, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1497, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 638, "effective_actions": 565, "physical_inputs": 1434, "selected_decisions": 1497}, "blarglike": {"completed_actions": 673, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1491, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 673, "effective_actions": 673, "physical_inputs": 1346, "selected_decisions": 1491}, "cavebots": {"completed_actions": 354, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1492, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 466, "effective_actions": 354, "physical_inputs": 1225, "selected_decisions": 1492}, "off_line": {"completed_actions": 324, "completed_without_physical_dispatch": 7, "cpu_opportunities": 1465, "cpu_suppressed_by_lifecycle": 3, "dispatched_actions": 317, "effective_actions": 324, "physical_inputs": 1433, "selected_decisions": 1465}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.5013014055179594, "execution_states": {"cancelled": 1926, "completed": 1916}, "terminal_executions": 3842}`
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `20318e10901245e7b2ca7b808de14050` at `1.6830933620221913s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `b717c6a9a8be4074ab3eca870bb7adeb` at `1.6924360360135324s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `109981aaffc542298d487efd26e6d7fe` at `2.0840909620164894s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `5325d08c9b5d45019c820cf8ce0bc48b` at `2.0926473880535923s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `63419ae653fd487797c4dac322e5e37e` at `2.4777677790261805s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `e2a0d239b09b4156a7eaf9a237ec3e52` at `2.4885712090181187s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `45040bb0ce454ecbad82e5a977806bbd` at `2.8832802360411733s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `bfc625c087c84f8bad01889edb68922d` at `2.8972713390248828s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `a7f7cf7d33f44af284ddf966eb78a5a7` at `3.2821215220028535s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `604cfdb106e64bbd921ea3d115dd4501` at `3.2935393880470656s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `e83bd18a4eae453b9e5b2a7aff1fc83a` at `3.67393200105289s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `72f19810fee245ce8820486f13db1510` at `3.686199423042126s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 115 of 115 eligible samples. 0 violated the rule.
Value: `{"eligible": 115, "verified": 115}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 21 of 21 eligible samples. 0 violated the rule.
Value: `{"eligible": 21, "verified": 21}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1402 of 1402 eligible samples. 0 violated the rule.
Value: `{"eligible": 1402, "verified": 1402}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 46}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 115, "games": {"asteroid_capitalist": {"count": 27, "median_s": 10.208495, "p95_s": 13.167221}, "blarglike": {"count": 29, "median_s": 5.142887, "p95_s": 10.72439}, "cavebots": {"count": 29, "median_s": 8.879213, "p95_s": 10.652269}, "off_line": {"count": 30, "median_s": 6.97856, "p95_s": 11.759819}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 5596, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.201/299.601s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.5993, "observed_s": 299.5993}, "blarglike": {"fraction": 0.9953264586459014, "lifecycle_s": 299.6015, "observed_s": 298.2013}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6012, "observed_s": 299.6012}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.5996, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.399/299.600s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5993, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6015, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6012, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859809559158289, "lifecycle_s": 299.5996, "observed_s": 295.3995, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"V889R06-20261205T024115Z_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 30.203322011977434, "first_observation_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R06-20261205T024115Z_r01_blarglike": {"actionable_guidance_delay_s": 31.40536554902792, "first_observation_id": "V889R06-20261205T024115Z_r01_blarglike:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R06-20261205T024115Z_r01_cavebots": {"actionable_guidance_delay_s": 25.004599618026987, "first_observation_id": "V889R06-20261205T024115Z_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}, "V889R06-20261205T024115Z_r01_off_line": {"actionable_guidance_delay_s": 19.20176998601528, "first_observation_id": "V889R06-20261205T024115Z_r01_off_line:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `44c43bbff4174ce5acbd24ffa9a2ca8d` at `Nones`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_blarglike/trace.jsonl` event `b772810f49d349faa9c134706b682468` at `Nones`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_cavebots/trace.jsonl` event `3890b33f6d25465796246333dc7e2345` at `Nones`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_off_line/trace.jsonl` event `451364055e6c44c29287a680b0be75c8` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 5374, "association_rate": 0.0, "associations": [{"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "8832c69e80a9427a927e4f1e4a70438d", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "1ef8514e1ec344a7a623d2a4b389194d", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "6fe772ecff054077aed1aee25065cac1", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "2a5e1687e0844629bbd415997b274dc3", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "6cfac31fe6c447a89292d149c21f0fca", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "c35aaf0bcdde40598955de6ec43d7c9c", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "6e954d1f3e714b0eb76026912e39879f", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "65555e5bcd0e4e369d82f97ec9afeef8", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "705a7a88c2ac43b799d4a0ab4bfb068d", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "038ce2269ef849659bd3ff66a7cb9754", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "f68fe759d03845a8bc605d5cdf1d84de", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "03427026096042b69b5a19010da87e2b", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "3b029398b9d8475885921796b974c6d9", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "37772d58cc5f41e29aa16ab8aaa6aef7", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "3af1d762b55b46b09513f59677c74bc2", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "bdeecbfae65249f6bc03ed464df39d29", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "cf3880a2eca743b9b58f22e1490eaf9f", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "e560bef8caa84080b457aabe3a97c810", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "0c3bf63d8b9841abb2adb57e19347df1", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "e1e2fc9c8462419681586e6728dbdc7c", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "70bc026b647e4a8e99fb25eb03dd1dfc", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "fd43bd08a50b428994b4caf82c87225c", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "155fc9e284ad4e579ee1da54ca16d861", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "bf40a40ce87b40759d425a378a5af4a0", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "9a756044e5eb485b9779f7892f133181", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "be670938633f41309f5d1650f6b1d657", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "6cb63900f0614a40aa010accad6205a1", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "093787e3122446968eb0fc62d4f74eb2", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "e7a7ccce10654bc3a16cde331b60a9a9", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "9a866a9c4be54ec99462e4bb3ee0418a", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "6e3aa735befd4347b128b5f87d6e7d73", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}, {"episode_id": "V889R06-20261205T024115Z_r01_asteroid_capitalist", "guidance_event_id": "5c04851a2841417283df88a068da5b78", "guidance_request_id": "cc81638b6de846c99ddbbe0264618ae4", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `8832c69e80a9427a927e4f1e4a70438d` at `30.400554676016327s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `1ef8514e1ec344a7a623d2a4b389194d` at `30.60113902197918s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `6fe772ecff054077aed1aee25065cac1` at `30.801188352983445s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `2a5e1687e0844629bbd415997b274dc3` at `31.00079890800407s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `6cfac31fe6c447a89292d149c21f0fca` at `31.201072830008343s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `c35aaf0bcdde40598955de6ec43d7c9c` at `31.400729621993378s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `6e954d1f3e714b0eb76026912e39879f` at `31.60135435499251s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `65555e5bcd0e4e369d82f97ec9afeef8` at `31.802324125019368s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `705a7a88c2ac43b799d4a0ab4bfb068d` at `32.000426475016866s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `038ce2269ef849659bd3ff66a7cb9754` at `32.20040366001194s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `f68fe759d03845a8bc605d5cdf1d84de` at `32.401057547016535s`.
Evidence: `episodes/V889R06-20261205T024115Z_r01_asteroid_capitalist/trace.jsonl` event `03427026096042b69b5a19010da87e2b` at `32.60075867199339s`.

### V82-01 — Indicator discovery and objective association: NOT_APPLICABLE
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Objective reward capability is disabled for this run.

### V82-02 — Indicator measurement integrity: NOT_APPLICABLE
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Objective reward capability is disabled for this run.

### V82-03 — Indicator temporal consistency: NOT_APPLICABLE
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Objective reward capability is disabled for this run.

### V82-04 — Objective reward semantics: NOT_APPLICABLE
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Objective reward capability is disabled for this run.

### V82-05 — Reward attribution: NOT_APPLICABLE
Expected: Attributed outcomes reference eligible physical executions.
Observed: Objective reward capability is disabled for this run.

### V82-06 — Objective reward learning influence: NOT_APPLICABLE
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: Objective reward capability is disabled for this run.

### V82-07 — Objective reward duplicate prevention: NOT_APPLICABLE
Expected: Each reward event produces at most one learning update.
Observed: Objective reward capability is disabled for this run.

### V82-08 — Evaluator isolation: NOT_APPLICABLE
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Objective reward capability is disabled for this run.

### V82-09 — Objective extraction runtime budget: NOT_APPLICABLE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Objective reward capability is disabled for this run.

### V82-10 — Offline reward/progress alignment: NOT_APPLICABLE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Objective reward capability is disabled for this run.

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 859, "events": 5485, "malformed": 0, "scene_transitions": 1, "trial_events": 4625}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Not applicable | F1-01 | NOT_APPLICABLE |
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
| F5-03 | Strategic proposal freshness | Partial | F5-03 | PASS |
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
| F6-05 | Macro completion and interruption consistency | Partial | R-07 | WARNING |
| F6-06 | Generated-controller source validation | Unimplemented | — | — |
| F6-07 | Generated-controller activation and initialization | Unimplemented | — | — |
| F6-08 | Controller action validity and applicability | Unimplemented | — | — |
| F6-09 | Controller failure, termination and fallback | Unimplemented | — | — |
| F6-10 | Actual controller utilization and gameplay contribution | Unimplemented | — | — |
| F7-01 | Decision cadence against the 200 ms target | Partial | R-04 | PASS |
| F7-02 | Missed decision boundaries and scheduling gaps | Covered | R-04 | PASS |
| F7-03 | Screenshot capture latency | Covered | R-01 | PASS |
| F7-04 | Decision computation latency | Covered | R-02 | PASS |
| F7-05 | Observation-to-action latency | Covered | R-03 | PASS |
| F7-06 | Exclusive execution ownership | Partial | R-08 | PASS |
| F7-07 | Intended versus dispatched input consistency | Partial | F7-07 | PASS |
| F7-08 | Execution completion and cancellation | Partial | R-07 | WARNING |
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
| F9-04 | Penalty applicability and contextual consistency | Not applicable | F9-04 | NOT_APPLICABLE |
| F9-05 | Penalty effectiveness against objective progress | Unimplemented | — | — |
| F9-06 | Exploration and exploitation balance | Unimplemented | — | — |
| F9-07 | Utilization of successful actions and strategies | Unimplemented | — | — |
| F9-08 | Behavioural improvement over the episode | Unimplemented | — | — |
| M-01 | Model request and response completeness | Partial | R-07 | WARNING |
| M-02 | Response contract and schema validity | Partial | R-06 | WARNING |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Partial | R-06 | WARNING |
| M-05 | Inference latency and latency outliers | Covered | M-05 | PASS |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | PASS |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | WARNING |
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


