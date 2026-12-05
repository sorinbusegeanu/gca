# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E11` / `V889R11-20261205T042849Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 160.0 | 0.027777777777777776 | 300.0 | 25 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 14 | 0 | 0 |
| cavebots | complete | 113.0 | 0.18833333333333332 | 300.0 | 28 | 0 | 0 |
| off_line | complete | 54.0 | 0.06914212548015365 | 300.0 | 30 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.07159077862617357 | 0.07159077862617357 | 0.07159077862617357 | 0.07159077862617357 | None |
| asteroid_capitalist | raw_score | 1 | 160.0 | 160.0 | 160.0 | 160.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.027777777777777776 | 0.027777777777777776 | 0.027777777777777776 | 0.027777777777777776 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 113.0 | 113.0 | 113.0 | 113.0 | None |
| cavebots | normalized_score | 1 | 0.18833333333333332 | 0.18833333333333332 | 0.18833333333333332 | 0.18833333333333332 | None |
| off_line | raw_score | 1 | 54.0 | 54.0 | 54.0 | 54.0 | None |
| off_line | normalized_score | 1 | 0.06914212548015365 | 0.06914212548015365 | 0.06914212548015365 | 0.06914212548015365 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.59989999999993}`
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
- score_reset_count: `2`
- score_resets: `[{"from": 160.0, "time_s": 126.336, "to": 0.0}, {"from": 110.0, "time_s": 194.938, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1546`
- held_input_control_s: `57.527749000000156`
- dispatch_rate_hz: `5.1602153405258155`
- dispatched_actions: `689`
- completed_actions: `626`
- cancelled_actions: `722`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4000000000000001, "uncertain": 298.1995}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4000000000000001`
- longest_lifecycle_without_input_s: `0.9999`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 2.0, "time_s": 72.637, "to": 0.0}, {"from": 1.0, "time_s": 110.855, "to": 0.0}, {"from": 1.0, "time_s": 150.15, "to": 0.0}, {"from": 1.0, "time_s": 228.748, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1235`
- held_input_control_s: `34.85967100000001`
- dispatch_rate_hz: `4.122169763300674`
- dispatched_actions: `617`
- completed_actions: `616`
- cancelled_actions: `877`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.5992}`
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
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1266`
- held_input_control_s: `129.21422899999993`
- dispatch_rate_hz: `4.225645462337683`
- dispatched_actions: `550`
- completed_actions: `425`
- cancelled_actions: `693`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4007, "title": 4.199999999999999}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.199999999999999`
- longest_lifecycle_without_input_s: `1.1998`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `8`
- score_resets: `[{"from": 25.0, "time_s": 72.153, "to": 3.0}, {"from": 54.0, "time_s": 134.279, "to": 5.0}, {"from": 42.0, "time_s": 163.334, "to": 0.0}, {"from": 18.0, "time_s": 198.406, "to": 3.0}, {"from": 20.0, "time_s": 205.42, "to": 1.0}, {"from": 2.0, "time_s": 226.461, "to": 0.0}, {"from": 18.0, "time_s": 257.522, "to": 1.0}, {"from": 7.0, "time_s": 294.594, "to": 5.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1441`
- held_input_control_s: `369.04911600000037`
- dispatch_rate_hz: `4.809735090739108`
- dispatched_actions: `314`
- completed_actions: `314`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.07159077862617357**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2356, "mean": 0.012011, "p95": 0.02632}, "decision_latency_s": {"count": 5996, "mean": 0.007782, "p95": 0.017145}, "observation_to_action_latency_s": {"count": 1981, "mean": 0.260142, "p95": 0.310257}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.051576, "p95": 0.101876}}` |
| effective_actions | `1981` |
| effective_actions_per_s | `1.650833` |
| model_calls | `97` |
| tokens | `{"completion_tokens": 41360, "prompt_tokens": 1529262, "total_tokens": 1570622}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 18}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 18}}` |
| blarglike strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 4}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 6, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 19}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 19}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 13, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 9}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 13}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 9}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R11-20261205T042849Z_r01/asteroid_capitalist | 9.963322 | 9.960675 | `{"rgb_color_analysis": 9.960523}` | 0.058174 | 0 | `{"rgb_color_analysis": 0}` |
| V889R11-20261205T042849Z_r01/blarglike | 11.282038 | 11.271156 | `{"rgb_color_analysis": 11.275654}` | 0.055896 | 0 | `{"rgb_color_analysis": 0}` |
| V889R11-20261205T042849Z_r01/cavebots | 12.187997 | 12.330934 | `{"rgb_color_analysis": 12.331305}` | 0.050563 | 0 | `{"rgb_color_analysis": 0}` |
| V889R11-20261205T042849Z_r01/off_line | 19.999094 | 19.997647 | `{"rgb_color_analysis": 19.169484}` | 0.021958 | 0 | `{"rgb_color_analysis": 244}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R11-20261205T042849Z_r01/asteroid_capitalist | 0.08333333333333333 | 0.08333333333333333 | 0.0 | 0.0 |
| V889R11-20261205T042849Z_r01/blarglike | 0.04666666666666667 | 0.04666666666666667 | 0.0 | 0.0 |
| V889R11-20261205T042849Z_r01/cavebots | 0.09333333333333334 | 0.09333333333333334 | 0.0 | 0.0 |
| V889R11-20261205T042849Z_r01/off_line | 0.1 | 0.1 | 0.0 | 0.0 |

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

- Total: `146.7 MiB` (153826309 bytes)
- Bytes by category: `{"other": 2351, "recording": 0, "run_metadata": 14382163, "screenshots": 50877008, "trace": 88564787}`
- Instrumentation total / mean per decision: `1.970507 s` / `0.328637 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E10 | 300.0 | 300.0 | historical_context | False | 0.09739492193057335 | -0.025804143304399785 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.09736522137382643 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
