# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "ablation_02_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.08787972733343975, "errors": [], "expected_aggregate": 0.08787972733343975, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.8.9"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 102594, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 135792719, "dropped": 0, "dropped_essential": 0, "events": 48901, "flush_complete": true, "flush_duration_s": 4.040601197630167e-05, "instrumentation_overhead_s": 2.8679609060054645, "producer_overhead_s": 0.03830017248401418, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 181, "saturation": 0, "serialization_s": 1.7381681387778372, "total_instrumentation_overhead_s": 2.9062610784894787, "trace_bytes": 135792719, "write_errors": 0, "writer_busy_s": 4.499377168540377, "writer_terminated": true, "written": 48901}, {"bytes_written": 25318115, "dropped": 0, "dropped_essential": 0, "events": 12627, "flush_complete": true, "flush_duration_s": 7.239601109176874e-05, "instrumentation_overhead_s": 0.6627941346960142, "producer_overhead_s": 0.03587582107866183, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 172, "saturation": 0, "serialization_s": 0.4182086054934189, "total_instrumentation_overhead_s": 0.698669955774676, "trace_bytes": 25318115, "write_errors": 0, "writer_busy_s": 1.2833769864519127, "writer_terminated": true, "written": 12627}, {"bytes_written": 60085085, "dropped": 0, "dropped_essential": 0, "events": 18053, "flush_complete": true, "flush_duration_s": 5.894101923331618e-05, "instrumentation_overhead_s": 1.4208502707770094, "producer_overhead_s": 0.03588386921910569, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 150, "saturation": 0, "serialization_s": 0.8169393774005584, "total_instrumentation_overhead_s": 1.4567341399961151, "trace_bytes": 60085085, "write_errors": 0, "writer_busy_s": 2.565609870303888, "writer_terminated": true, "written": 18053}, {"bytes_written": 44681595, "dropped": 0, "dropped_essential": 0, "events": 23009, "flush_complete": true, "flush_duration_s": 5.776900798082352e-05, "instrumentation_overhead_s": 1.2250428898259997, "producer_overhead_s": 0.024901207245420665, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 197, "saturation": 0, "serialization_s": 0.6308361543924548, "total_instrumentation_overhead_s": 1.2499440970714204, "trace_bytes": 44681595, "write_errors": 0, "writer_busy_s": 1.8066456649103202, "writer_terminated": true, "written": 23009}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5991, "mean_s": 0.04041711934568519, "p95_s": 0.080718, "threshold_s": 0.5}`
Evidence: `episodes/ablation_02_r01_cavebots/trace.jsonl` event `1825acef0ea34b4b97f18e286b8f28f7` at `1.3356s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5991, "mean_s": 0.009557102820898014, "p95_s": 0.017697, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2162, "mean_s": 0.25112449822398797, "p95_s": 0.29533324745716527, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 5 decision boundaries were missed.
Value: `{"attributed_boundaries": 5, "attribution": [{"clock": "recorded", "event_id": "aa7da88963fb4dbda7a8e49760592d49", "game": "cavebots", "missed": 4, "observation_id": "ablation_02_r01_cavebots:2", "phase_overlap": {"steady_capture": 4}, "previous_observation_id": "ablation_02_r01_cavebots:1"}, {"clock": "recorded", "event_id": "3dec0440f75e47088a26944f11218a04", "game": "cavebots", "missed": 1, "observation_id": "ablation_02_r01_cavebots:530", "phase_overlap": {"cpu": 1}, "previous_observation_id": "ablation_02_r01_cavebots:529"}], "count": 5, "phase_boundary_overlaps": {"cpu": 1, "steady_capture": 4}}`
Evidence: `episodes/ablation_02_r01_cavebots/trace.jsonl` event `aa7da88963fb4dbda7a8e49760592d49` at `1.4004368350142613s`.
Evidence: `episodes/ablation_02_r01_cavebots/trace.jsonl` event `3dec0440f75e47088a26944f11218a04` at `107.20128943701275s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: 13 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 13, "post_episode_parse_failures": 13}`
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `0ee66cc99739459db29a6fb359679730` at `300.71197990799556s`.
Evidence: `episodes/ablation_02_r01_blarglike/trace.jsonl` event `2e663cd8b1b247438aa22e22fcd9db9e` at `300.75167862401577s`.
Evidence: `episodes/ablation_02_r01_blarglike/trace.jsonl` event `d2f81aefe7f14f06b9bcd61dc4c4aba7` at `300.7522501180065s`.
Evidence: `episodes/ablation_02_r01_cavebots/trace.jsonl` event `060889dc53ca444ba8113af1da2527a4` at `300.3861994059989s`.
Evidence: `episodes/ablation_02_r01_cavebots/trace.jsonl` event `e61fcb992bba4d7e958b8be777413994` at `300.38638831098797s`.
Evidence: `episodes/ablation_02_r01_cavebots/trace.jsonl` event `75a0447e43534facbe5682725e5565f6` at `300.3864354399848s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `cd8426ee64d2481abcf4de340304bf15` at `300.3608205509954s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `7a86a866429948ee9cd141f8aa35050d` at `300.3609001209843s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `67e27bc1df7d41fcbbb355b878f3d7f5` at `300.36094129795674s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `b7989e52b95b4374af19f1cf7c0d220e` at `300.36157013999764s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `a7f801aeabaa469889ce0a55f35af3bb` at `300.3618189669796s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `53de0632770e434fa7034b2a9fa6f4f8` at `300.3622714279918s`.

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.842399 s; successful requests 582/1727; stage samples 4060.
Value: `{"recommendation_age_s": {"count": 582, "max": 1.36341, "mean": 0.651267, "median": 0.646412, "p95": 0.842399, "p99": 0.879969}, "stage_latency_s": {"arbitration_to_dispatch_s": {"count": 5, "max": 0.200933, "mean": 0.199369, "median": 0.199647, "p95": 0.200933, "p99": 0.200933}, "capture_to_arbitration_s": {"count": 582, "max": 1.36341, "mean": 0.651267, "median": 0.646412, "p95": 0.842399, "p99": 0.879969}, "capture_to_completion_s": {"count": 582, "max": 1.355052, "mean": 0.552128, "median": 0.55077, "p95": 0.65262, "p99": 0.694114}, "inference_s": {"count": 582, "max": 0.446145, "mean": 0.401343, "median": 0.40209, "p95": 0.43114, "p99": 0.439159}, "preprocessing_s": {"count": 1727, "max": 0.112157, "mean": 0.017538, "median": 0.01494, "p95": 0.035917, "p99": 0.042109}, "queue_wait_s": {"count": 582, "max": 0.196113, "mean": 0.089556, "median": 0.086075, "p95": 0.186944, "p99": 0.193958}}, "submitted": 1727, "successful": 582}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 13, "cpu_agreement": 0, "dispatched": 9, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 98, "selected": 24, "visual_view_counts": {"crop": 2718, "overview": 1727}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "d1a44586de6e4a1c80e500a3fd254cde"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "328b9a58d3d8417a8d5fe4a93e200f34"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "b510cec48de0418ead7c2e4fe4e99330"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "7a3383f46a234194a8ceda340f0b35b8"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "fb76b27c02124233a420a1b74d419400"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "527ca31b8dad4e9682b8b93027d94b55"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "44dd8095afc644ba98d27d9876270637"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "3481e1fe6f8d4aba82541b54c9b6cf9d"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "f12fb27be4ad4ef19f242d7494a3826d"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "974514a341904b25ac5660c82839f40f"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "918525c5ae2c4a958671fc2560b08d13"}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "expected": "acceptance, rejection or expiry", "id": "64fe949ddc35483db91d2b3c346d3ae3"}, {"episode_id": "ablation_02_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "6c43e92ca6734b48ad575da9b327ef9b"}, {"episode_id": "ablation_02_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "ea3446da1d2a45bebbbd8acbf9d9c7ca"}, {"episode_id": "ablation_02_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "b718963648234ef698733ad6707801f3"}, {"episode_id": "ablation_02_r01_blarglike", "expected": "acceptance, rejection or expiry", "id": "6a92834ca4d04eac81538036aa29b515"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "2a2aaccd83c24748a1cb12f886a38443"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "baa579ccf8804c84b0b5bbdb28e55ec7"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "69c30718b50847b99794685de3188680"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "da86f7ecf31d4701864cbd6c51f1f3ae"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "88fbd9dea4e74002820b2541d3ec9fd1"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "c7ef5fa0154f4bc78d8e9bd43cdcd4ef"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "aa43e11c2013458caeb7114ce6651d91"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "f8e34bccaa0842f7bdede16115b4b4cf"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "cc2b34bad5f4446ab1a54fcd3402df27"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "d4b262c09c6241d6a52614a24a9943ce"}, {"episode_id": "ablation_02_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "f4e34574fce74842b1c2dda35603817b"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "b89c49edd2c4418ab5626b12ec9a7bbc"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "d1953963ee4746e0934d79ca6677cc3f"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "fb4bafab37684969bcc564ec990fdda8"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "f0bca82f2deb44e4b22b2ee63a892d8f"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "08ca709efa3244d99c1e998a25ae86bb"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "909291183622422aaa2596a80f61477f"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "0fe7c006e4344f5da011ad59b67f7df1"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ba535130d1c44a1baaf2bfdbe48291bd"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "497322c98fa5473bbb97b2138d7470eb"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "bceb0e13bc5448089932e09ec0acbddc"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "14bce3603e164709b4ecb8d5a371966e"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "6ba603789b814e8c8b9f67b5f66db4be"}, {"episode_id": "ablation_02_r01_off_line", "expected": "acceptance, rejection or expiry", "id": "ecdfc51d434a4c8aaa122978bca3c42e"}], "proposals": 88, "requests": 103, "responses": 103, "unmatched": 40}`
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `0b3064ea79b141088ac9bbf8c55b13c1` at `300.7121731209918s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `f16d23460b2242b2a4e00320ed39ff55` at `300.71218484302517s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `c187ba59b2dd4adba458ecaf6cdf449b` at `300.7121962350211s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `2d620741178842938dc23304511bae31` at `300.71220764599275s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `f07946c393b7423380a105d2a43a685f` at `300.7122192780371s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `986dd29a857848e0896bca25c018770e` at `300.71223106002435s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `5a562d64ef9744709a35b7cb1543fd86` at `300.71226622600807s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `695b05a6504f439fa739e82694f6dddb` at `300.71229004103225s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `a2891696242e425e90453db68f1565cc` at `300.7123012820375s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `e19e61399a9b468db9d50438b2049641` at `300.7123357470264s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `538a2d2315614079b74fad55ea004390` at `300.7124167290167s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `4fa95436eed042efb97c76c8b4ce84a3` at `300.7125513519859s`.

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
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1494, "lifecycle_samples": 1494, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 623, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1495, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 623, "effective_actions": 623, "physical_inputs": 1787, "selected_decisions": 1495}, "blarglike": {"completed_actions": 762, "completed_without_physical_dispatch": 7, "cpu_opportunities": 1482, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 756, "effective_actions": 762, "physical_inputs": 1515, "selected_decisions": 1482}, "cavebots": {"completed_actions": 473, "completed_without_physical_dispatch": 5, "cpu_opportunities": 1422, "cpu_suppressed_by_lifecycle": 9, "dispatched_actions": 469, "effective_actions": 473, "physical_inputs": 1127, "selected_decisions": 1422}, "off_line": {"completed_actions": 305, "completed_without_physical_dispatch": 31, "cpu_opportunities": 1225, "cpu_suppressed_by_lifecycle": 74, "dispatched_actions": 274, "effective_actions": 305, "physical_inputs": 956, "selected_decisions": 1225}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.006887052341597796, "execution_states": {"cancelled": 15, "completed": 2163}, "terminal_executions": 2178}`
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `598de04958fc4c6899c6886e1938a1a9` at `300.7106251229998s`.
Evidence: `episodes/ablation_02_r01_blarglike/trace.jsonl` event `f59691d9f044482bb2201f7e1d74919a` at `60.0966326870257s`.
Evidence: `episodes/ablation_02_r01_blarglike/trace.jsonl` event `599e9cf1cfa54f448fa65852181d2fc3` at `129.09792908700183s`.
Evidence: `episodes/ablation_02_r01_blarglike/trace.jsonl` event `8d537edc30cd426bbb22ba14194698a4` at `218.09448383399285s`.
Evidence: `episodes/ablation_02_r01_blarglike/trace.jsonl` event `fc8be2c37d0f4e0ab2614aa98a72a942` at `300.48952375899535s`.
Evidence: `episodes/ablation_02_r01_cavebots/trace.jsonl` event `38c3c5a853674b1ab8942d7efe92832d` at `219.38169543998083s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `7ef457cd4297476e80435fbd911740d1` at `64.7647399759735s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `97185b75a65440c1abaa911bb55c08e8` at `64.96267399500357s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `3adbf292cb43421382e2480e032985c1` at `108.56347222300246s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `deec390f5e364f278dda8fc5e386432e` at `153.16486432997044s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `c4b7751c1fa142dea8682325fa183ad0` at `156.96491547999904s`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `cccfd36b862f4a2396d3833dbe55bed6` at `251.9657411639928s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5991 of 5991 eligible samples. 0 violated the rule.
Value: `{"eligible": 5991, "verified": 5991}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 64 of 64 eligible samples. 0 violated the rule.
Value: `{"eligible": 64, "verified": 64}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 20 of 20 eligible samples. 0 violated the rule.
Value: `{"eligible": 20, "verified": 20}`

### F7-07 — Dispatch reconciliation: FAIL
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 1873 of 1873 eligible samples. 1 violated the rule.
Value: `{"eligible": 1873, "verified": 1873}`
Evidence: `episodes/ablation_02_r01_blarglike/trace.jsonl` event `9bb4a258749e46cc82aca461a4f20438` at `59.165554541978054s`.

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 29}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 101, "games": {"asteroid_capitalist": {"count": 27, "median_s": 8.329209, "p95_s": 13.766768}, "blarglike": {"count": 19, "median_s": 6.927835, "p95_s": 39.617944}, "cavebots": {"count": 24, "median_s": 7.556256, "p95_s": 23.222143}, "off_line": {"count": 31, "median_s": 5.427222, "p95_s": 14.88406}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 400, "intentionally_evicted": 533, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"ablation_02_r01_asteroid_capitalist": 19.90868654398946, "ablation_02_r01_blarglike": 35.28893772599986, "ablation_02_r01_cavebots": 23.973568862944376, "ablation_02_r01_off_line": 27.35819099895889}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: blarglike: uncertain/unknown 298.200/299.599s=0.995 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 0.07943782207623454, "lifecycle_s": 299.5991, "observed_s": 23.799500000000002}, "blarglike": {"fraction": 0.9953274287840934, "lifecycle_s": 299.5995, "observed_s": 298.1996}, "cavebots": {"fraction": 0.046709581635793335, "lifecycle_s": 299.6002, "observed_s": 13.994200000000008}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.60080000000005, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5991, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.5995, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6002, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": false, "fraction": 0.22630046381718605, "lifecycle_s": 299.60080000000005, "observed_s": 67.7998, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 5, "cues": 14, "unattributed": 5, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"ablation_02_r01_asteroid_capitalist": 19.90868654398946, "ablation_02_r01_blarglike": 35.28893772599986, "ablation_02_r01_cavebots": 23.973568862944376, "ablation_02_r01_off_line": 27.35819099895889}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"ablation_02_r01_asteroid_capitalist": {"actionable_guidance_delay_s": 19.00164458999643, "first_observation_id": "ablation_02_r01_asteroid_capitalist:0", "objective_request_delay_s": 0.016792066977359354, "provisional_before_first_decision": true, "validated_objective_delay_s": 19.001388258999214}, "ablation_02_r01_blarglike": {"actionable_guidance_delay_s": 34.60091320803622, "first_observation_id": "ablation_02_r01_blarglike:0", "objective_request_delay_s": 10.211072392994538, "provisional_before_first_decision": true, "validated_objective_delay_s": 34.600667716003954}, "ablation_02_r01_cavebots": {"actionable_guidance_delay_s": 23.40020894695772, "first_observation_id": "ablation_02_r01_cavebots:0", "objective_request_delay_s": 0.010736942000221461, "provisional_before_first_decision": true, "validated_objective_delay_s": 23.399972624029033}, "ablation_02_r01_off_line": {"actionable_guidance_delay_s": 26.801286840985995, "first_observation_id": "ablation_02_r01_off_line:0", "objective_request_delay_s": 4.804850872023962, "provisional_before_first_decision": true, "validated_objective_delay_s": 26.801058983022813}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `147dda32ced14d0893f1cefb452a0b68` at `Nones`.
Evidence: `episodes/ablation_02_r01_blarglike/trace.jsonl` event `a55fbdee76904440a098bdc562d7df04` at `Nones`.
Evidence: `episodes/ablation_02_r01_cavebots/trace.jsonl` event `c9285357d25a4855a0a70e6fcde04834` at `Nones`.
Evidence: `episodes/ablation_02_r01_off_line/trace.jsonl` event `5851b3dc204946dd8973a1a069a32ce0` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 3293, "association_rate": 0.0, "associations": [{"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "48645bd1120c44c68a75f08c3ca556c3", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "1193156dac9843b68ff2a6f52421c419", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "6b5a10eed00942c99fb666f273922a13", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "bd118b9aa1a5424296517650c3118135", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "c70b23cc2ab24b2480d5c2344e6a435e", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "29be596624344b13be65445edc0d58b4", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "39ad2ef07c70447b9a84b55dc8bb87b6", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "778f340d527a4663886ef9f975f98d90", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "2565442415f54f58bf030f2b36322737", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "c5b7b1072a7f422884e7f5d2bcfe5080", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "8740b831601a45ac9d672750e9cc194b", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "99a58f142c0545f181665af215b1521a", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "3ac8036ae0ec4efab0b58e562c4e763b", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "780b17d965c34b1990285b5107bd0365", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "b7fe8017b87c48b5b644f2fba09107b8", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "57f0e05f4a824b4b8d2ac348976b7552", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "ff639ddbc57a43c08b10f979b19b8a72", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "f4083c1260714e47af6b509f7fb69873", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "2a2c51379ed4449caf4c9a16cf607ab4", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "492b6324db3944a5bc6d67d507c920b1", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "ab6ca31ca38341c88c83f3f40ba003ed", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "80ddcc80386740a782414af4a0a2cdb0", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "34daedcbcfb740cb8f0f16f97db83fd2", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "6455bd9ff0d342de87823544fae28bc9", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "d77067be4c9b47ce9d403826c676eb71", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "15028997198e49f79ded8355e41c429b", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "41d4d619475742fb8dbea03828829d4d", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "f8cbc7c5af59470fb7d2a90f86255e6f", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "dc01ab9691604c499470f0e69fb9eb0b", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "497346132db34e99b1fae419d3909a6c", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "dfac8189f41843a8b56a0fd8f365e704", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}, {"episode_id": "ablation_02_r01_asteroid_capitalist", "guidance_event_id": "c99b0ebb9777481aa00f1b3aa722cefe", "guidance_request_id": "da114feaad074865b4b698b2fa2b9b65", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `48645bd1120c44c68a75f08c3ca556c3` at `92.8015245780116s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `1193156dac9843b68ff2a6f52421c419` at `93.00087387301028s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `6b5a10eed00942c99fb666f273922a13` at `93.20173413504381s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `bd118b9aa1a5424296517650c3118135` at `93.40060470002936s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `c70b23cc2ab24b2480d5c2344e6a435e` at `93.60176460503135s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `29be596624344b13be65445edc0d58b4` at `93.80108337302227s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `39ad2ef07c70447b9a84b55dc8bb87b6` at `94.00163968402194s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `778f340d527a4663886ef9f975f98d90` at `94.20093976601493s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `2565442415f54f58bf030f2b36322737` at `94.40083416498965s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `c5b7b1072a7f422884e7f5d2bcfe5080` at `94.60107724904083s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `8740b831601a45ac9d672750e9cc194b` at `94.80069844401442s`.
Evidence: `episodes/ablation_02_r01_asteroid_capitalist/trace.jsonl` event `99a58f142c0545f181665af215b1521a` at `95.00087569403695s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 12/12.
Value: `{"discovery_events": 12, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 1464}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 1464}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 1464, "invalid": 0}`

### V82-05 — Reward attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed outcomes reference eligible physical executions.
Observed: Attributed reward events reference a physical-dispatch trace record.
Value: `{"attributed": 0, "unmatched": 0}`

### V82-06 — Objective reward learning influence: INSUFFICIENT_EVIDENCE
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: CPU updates require attributed execution, candidate identity and applied learning evidence.
Value: `{"invalid": 0, "learning_updates": 0}`

### V82-07 — Objective reward duplicate prevention: INSUFFICIENT_EVIDENCE
Expected: Each reward event produces at most one learning update.
Observed: Each reward event is applied no more than once.
Value: `{"duplicate_updates": 0, "learning_updates": 0}`

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 2940}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 1464, "score_samples": 1191}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 273, "events": 3003, "malformed": 0, "scene_transitions": 4, "trial_events": 2726}`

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
| F7-01 | Decision cadence against the 200 ms target | Partial | R-04 | WARNING |
| F7-02 | Missed decision boundaries and scheduling gaps | Covered | R-04 | WARNING |
| F7-03 | Screenshot capture latency | Covered | R-01 | WARNING |
| F7-04 | Decision computation latency | Covered | R-02 | PASS |
| F7-05 | Observation-to-action latency | Covered | R-03 | PASS |
| F7-06 | Exclusive execution ownership | Partial | R-08 | PASS |
| F7-07 | Intended versus dispatched input consistency | Partial | F7-07 | FAIL |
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


