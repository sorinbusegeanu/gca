# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E04` / `V889E04-20261204T222422Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 90.0 | 0.015625 | 300.0 | 26 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 29 | 0 | 0 |
| cavebots | complete | 132.0 | 0.22 | 300.0 | 28 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06690881081946223 | 0.06690881081946223 | 0.06690881081946223 | 0.06690881081946223 | None |
| asteroid_capitalist | raw_score | 1 | 90.0 | 90.0 | 90.0 | 90.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.015625 | 0.015625 | 0.015625 | 0.015625 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 132.0 | 132.0 | 132.0 | 132.0 | None |
| cavebots | normalized_score | 1 | 0.22 | 0.22 | 0.22 | 0.22 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.5998}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 20.0, "time_s": 82.682, "to": 0.0}, {"from": 90.0, "time_s": 167.339, "to": 0.0}, {"from": 80.0, "time_s": 263.176, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1362`
- held_input_control_s: `63.12118199999986`
- dispatch_rate_hz: `4.546064449976268`
- dispatched_actions: `651`
- completed_actions: `595`
- cancelled_actions: `642`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4004, "uncertain": 298.1993}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4004`
- longest_lifecycle_without_input_s: `0.9993`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `6`
- score_resets: `[{"from": 1.0, "time_s": 41.277, "to": 0.0}, {"from": 1.0, "time_s": 79.55, "to": 0.0}, {"from": 1.0, "time_s": 112.784, "to": 0.0}, {"from": 1.0, "time_s": 152.04, "to": 0.0}, {"from": 1.0, "time_s": 185.245, "to": 0.0}, {"from": 1.0, "time_s": 215.497, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1349`
- held_input_control_s: `38.09533399999994`
- dispatch_rate_hz: `4.50267473565561`
- dispatched_actions: `674`
- completed_actions: `673`
- cancelled_actions: `820`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6005}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 132.0, "time_s": 169.43, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1392`
- held_input_control_s: `214.87196000000006`
- dispatch_rate_hz: `4.646187172584825`
- dispatched_actions: `496`
- completed_actions: `404`
- cancelled_actions: `438`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.40049999999997, "title": 4.199599999999999}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.199599999999999`
- longest_lifecycle_without_input_s: `1.2008999999999999`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `10`
- score_resets: `[{"from": 25.0, "time_s": 22.049, "to": 1.0}, {"from": 1.0, "time_s": 42.088, "to": 0.0}, {"from": 14.0, "time_s": 63.13, "to": 0.0}, {"from": 12.0, "time_s": 104.211, "to": 1.0}, {"from": 13.0, "time_s": 143.286, "to": 1.0}, {"from": 6.0, "time_s": 162.324, "to": 1.0}, {"from": 3.0, "time_s": 196.39, "to": 2.0}, {"from": 6.0, "time_s": 225.445, "to": 5.0}, {"from": 6.0, "time_s": 254.5, "to": 1.0}, {"from": 3.0, "time_s": 282.556, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1418`
- held_input_control_s: `360.7416650000003`
- dispatch_rate_hz: `4.7329757233058345`
- dispatched_actions: `315`
- completed_actions: `322`
- cancelled_actions: `5`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06690881081946223**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2283, "mean": 0.011989, "p95": 0.025708}, "decision_latency_s": {"count": 5995, "mean": 0.00795, "p95": 0.018025}, "observation_to_action_latency_s": {"count": 1988, "mean": 0.265009, "p95": 0.315133}, "screenshot_capture_latency_s": {"count": 5995, "mean": 0.05681, "p95": 0.106581}}` |
| effective_actions | `1994` |
| effective_actions_per_s | `1.661667` |
| model_calls | `114` |
| tokens | `{"completion_tokens": 38076, "prompt_tokens": 1860563, "total_tokens": 1898639}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"lifecycle_recovery": 1, "minimal_coaching": 1, "rejection_investigation": 1, "strategy_reassessment": 22}` |
| asteroid_capitalist strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 22}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "strategy_reassessment": 26}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 26}}` |
| cavebots strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 2, "rejection_investigation": 1, "strategy_reassessment": 22}` |
| cavebots strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 2}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 22}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 15, "minimal_coaching": 1, "strategy_reassessment": 14}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 15}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 14}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E04-20261204T222422Z_r01/asteroid_capitalist | 10.027281 | 10.031898 | `{"rgb_color_analysis": 10.031931}` | 0.063435 | 0 | `{"rgb_color_analysis": 0}` |
| V889E04-20261204T222422Z_r01/blarglike | 11.294191 | 11.272052 | `{"rgb_color_analysis": 11.271043}` | 0.055474 | 0 | `{"rgb_color_analysis": 0}` |
| V889E04-20261204T222422Z_r01/cavebots | 11.130244 | 11.286589 | `{"rgb_color_analysis": 11.294668}` | 0.054576 | 0 | `{"rgb_color_analysis": 0}` |
| V889E04-20261204T222422Z_r01/off_line | 19.999962 | 19.997973 | `{"rgb_color_analysis": 19.165888}` | 0.036026 | 0 | `{"rgb_color_analysis": 246}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E04-20261204T222422Z_r01/asteroid_capitalist | 0.08666666666666667 | 0.08666666666666667 | 0.0 | 0.0 |
| V889E04-20261204T222422Z_r01/blarglike | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889E04-20261204T222422Z_r01/cavebots | 0.09333333333333334 | 0.09333333333333334 | 0.0 | 0.0 |
| V889E04-20261204T222422Z_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 0.0 | 0.0 |

## Tactical VLM

Server `disabled`; warm-up `disabled`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `0`; valid / invalid / expired / abstained `0` / `0` / `0` / `0`; errors `0`.
Latency mean / p95 / p99 `None` / `None` / `None` seconds; recommendation age mean / p95 `None` / `None` seconds.
CPU agreement `0`; accepted / selected / dispatched `0` / `0` / `0`; text / image / output tokens `0` / `None` / `0`.
Proposal kinds `{}`; CPU decisions changed by tactical input `0` / `0` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{}`; validated visual findings `0`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s None / None / None; capture_to_arbitration_s None / None / None; capture_to_completion_s None / None / None; inference_s None / None / None; preprocessing_s None / None / None; queue_wait_s None / None / None
GPU telemetry available: `False`.

## Artifact and instrumentation footprint

- Total: `141.392 MiB` (148260357 bytes)
- Bytes by category: `{"other": 2349, "recording": 0, "run_metadata": 14186199, "screenshots": 48049057, "trace": 86022752}`
- Instrumentation total / mean per decision: `1.95328 s` / `0.325818 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E03 | 300.0 | 300.0 | historical_context | False | 0.07024009905391948 | -0.003331288234457247 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.10204718918053776 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
