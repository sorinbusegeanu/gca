# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E05` / `V889E05-20261204T225008Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 170.0 | 0.029513888888888888 | 300.0 | 29 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 29 | 0 | 0 |
| cavebots | complete | 128.0 | 0.21333333333333335 | 300.0 | 28 | 0 | 0 |
| off_line | complete | 27.0 | 0.034571062740076826 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06935457124057476 | 0.06935457124057476 | 0.06935457124057476 | 0.06935457124057476 | None |
| asteroid_capitalist | raw_score | 1 | 170.0 | 170.0 | 170.0 | 170.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.029513888888888888 | 0.029513888888888888 | 0.029513888888888888 | 0.029513888888888888 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 128.0 | 128.0 | 128.0 | 128.0 | None |
| cavebots | normalized_score | 1 | 0.21333333333333335 | 0.21333333333333335 | 0.21333333333333335 | 0.21333333333333335 | None |
| off_line | raw_score | 1 | 27.0 | 27.0 | 27.0 | 27.0 | None |
| off_line | normalized_score | 1 | 0.034571062740076826 | 0.034571062740076826 | 0.034571062740076826 | 0.034571062740076826 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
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
- score_reset_count: `1`
- score_resets: `[{"from": 170.0, "time_s": 165.516, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1460`
- held_input_control_s: `54.70870000000001`
- dispatch_rate_hz: `4.873177231447881`
- dispatched_actions: `684`
- completed_actions: `614`
- cancelled_actions: `727`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3999, "uncertain": 298.2002}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3999`
- longest_lifecycle_without_input_s: `0.9998`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `7`
- score_resets: `[{"from": 1.0, "time_s": 37.313, "to": 0.0}, {"from": 1.0, "time_s": 70.513, "to": 0.0}, {"from": 1.0, "time_s": 122.92, "to": 0.0}, {"from": 1.0, "time_s": 164.242, "to": 0.0}, {"from": 1.0, "time_s": 196.469, "to": 0.0}, {"from": 1.0, "time_s": 233.728, "to": 0.0}, {"from": 1.0, "time_s": 269.989, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1402`
- held_input_control_s: `39.63488099999988`
- dispatch_rate_hz: `4.67957120174526`
- dispatched_actions: `700`
- completed_actions: `698`
- cancelled_actions: `794`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.5986}`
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
- score_resets: `[{"from": 116.0, "time_s": 160.294, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1223`
- held_input_control_s: `136.73063999999977`
- dispatch_rate_hz: `4.08212855467282`
- dispatched_actions: `548`
- completed_actions: `428`
- cancelled_actions: `554`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.39989999999995, "title": 4.1995000000000005}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1995000000000005`
- longest_lifecycle_without_input_s: `1.1997`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `12`
- score_resets: `[{"from": 25.0, "time_s": 10.025, "to": 1.0}, {"from": 3.0, "time_s": 32.069, "to": 1.0}, {"from": 27.0, "time_s": 52.105, "to": 1.0}, {"from": 6.0, "time_s": 114.231, "to": 1.0}, {"from": 2.0, "time_s": 133.268, "to": 0.0}, {"from": 6.0, "time_s": 153.307, "to": 3.0}, {"from": 6.0, "time_s": 172.346, "to": 5.0}, {"from": 18.0, "time_s": 195.391, "to": 2.0}, {"from": 12.0, "time_s": 232.462, "to": 1.0}, {"from": 6.0, "time_s": 253.501, "to": 2.0}, {"from": 6.0, "time_s": 279.552, "to": 2.0}, {"from": 5.0, "time_s": 297.585, "to": 3.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1448`
- held_input_control_s: `365.63670399999984`
- dispatch_rate_hz: `4.833120493565742`
- dispatched_actions: `319`
- completed_actions: `323`
- cancelled_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06935457124057476**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2439, "mean": 0.012105, "p95": 0.02508}, "decision_latency_s": {"count": 5995, "mean": 0.007526, "p95": 0.016843}, "observation_to_action_latency_s": {"count": 2060, "mean": 0.265374, "p95": 0.313462}, "screenshot_capture_latency_s": {"count": 5995, "mean": 0.057566, "p95": 0.104592}}` |
| effective_actions | `2063` |
| effective_actions_per_s | `1.719167` |
| model_calls | `117` |
| tokens | `{"completion_tokens": 35096, "prompt_tokens": 1855448, "total_tokens": 1890544}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"lifecycle_recovery": 1, "minimal_coaching": 1, "rejection_investigation": 1, "strategy_reassessment": 25}` |
| asteroid_capitalist strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 25}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "strategy_reassessment": 25}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 25}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"lifecycle_recovery": 1, "minimal_coaching": 1, "rejection_investigation": 1, "strategy_reassessment": 24}` |
| cavebots strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 24}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 15, "minimal_coaching": 1, "strategy_reassessment": 14}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 15}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 14}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E05-20261204T225008Z_r01/asteroid_capitalist | 9.971396 | 9.976115 | `{"rgb_color_analysis": 9.977897}` | 0.061627 | 0 | `{"rgb_color_analysis": 0}` |
| V889E05-20261204T225008Z_r01/blarglike | 11.25358 | 11.2301 | `{"rgb_color_analysis": 11.231482}` | 0.055952 | 0 | `{"rgb_color_analysis": 0}` |
| V889E05-20261204T225008Z_r01/cavebots | 10.907981 | 11.031717 | `{"rgb_color_analysis": 11.037899}` | 0.056593 | 0 | `{"rgb_color_analysis": 0}` |
| V889E05-20261204T225008Z_r01/off_line | 20.002969 | 20.001539 | `{"rgb_color_analysis": 19.172075}` | 0.038841 | 0 | `{"rgb_color_analysis": 244}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E05-20261204T225008Z_r01/asteroid_capitalist | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889E05-20261204T225008Z_r01/blarglike | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889E05-20261204T225008Z_r01/cavebots | 0.09333333333333334 | 0.09333333333333334 | 0.0 | 0.0 |
| V889E05-20261204T225008Z_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 0.0 | 0.0 |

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

- Total: `143.199 MiB` (150155516 bytes)
- Bytes by category: `{"other": 2344, "recording": 0, "run_metadata": 14401682, "screenshots": 47134358, "trace": 88617132}`
- Instrumentation total / mean per decision: `2.034325 s` / `0.339337 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E04 | 300.0 | 300.0 | historical_context | False | 0.06690881081946223 | 0.002445760421112525 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.09960142875942524 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
