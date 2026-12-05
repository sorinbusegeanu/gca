# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E02` / `V889E02-20261204T213246Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 140.0 | 0.024305555555555556 | 300.0 | 0 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 0 | 0 | 0 |
| cavebots | complete | 122.0 | 0.20333333333333334 | 300.0 | 0 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06491228304168445 | 0.06491228304168445 | 0.06491228304168445 | 0.06491228304168445 | None |
| asteroid_capitalist | raw_score | 1 | 140.0 | 140.0 | 140.0 | 140.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.024305555555555556 | 0.024305555555555556 | 0.024305555555555556 | 0.024305555555555556 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 122.0 | 122.0 | 122.0 | 122.0 | None |
| cavebots | normalized_score | 1 | 0.20333333333333334 | 0.20333333333333334 | 0.20333333333333334 | 0.20333333333333334 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.60009999999994}`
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
- score_resets: `[{"from": 70.0, "time_s": 182.735, "to": 0.0}, {"from": 120.0, "time_s": 255.305, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1400`
- held_input_control_s: `79.76619299999982`
- dispatch_rate_hz: `4.672895636550189`
- dispatched_actions: `630`
- completed_actions: `579`
- cancelled_actions: `618`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3994, "uncertain": 298.2003}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3994`
- longest_lifecycle_without_input_s: `1.0001`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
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
- physical_inputs: `1279`
- held_input_control_s: `35.728415999999946`
- dispatch_rate_hz: `4.2690296418854885`
- dispatched_actions: `639`
- completed_actions: `638`
- cancelled_actions: `855`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.61870000000005}`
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
- score_resets: `[{"from": 122.0, "time_s": 180.615, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1298`
- held_input_control_s: `202.61481600000016`
- dispatch_rate_hz: `4.3321728583696535`
- dispatched_actions: `488`
- completed_actions: `363`
- cancelled_actions: `489`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4006, "title": 4.1997}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1997`
- longest_lifecycle_without_input_s: `1.1998`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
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
- physical_inputs: `1455`
- held_input_control_s: `385.0836879999997`
- dispatch_rate_hz: `4.856470437446157`
- dispatched_actions: `300`
- completed_actions: `300`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06491228304168445**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2233, "mean": 0.011339, "p95": 0.024244}, "decision_latency_s": {"count": 5996, "mean": 0.007053, "p95": 0.014215}, "observation_to_action_latency_s": {"count": 1880, "mean": 0.264275, "p95": 0.314976}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.05628, "p95": 0.10622}}` |
| effective_actions | `1880` |
| effective_actions_per_s | `1.566667` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E02-20261204T213246Z_r01/asteroid_capitalist | 9.94767 | 9.941059 | `{"rgb_color_analysis": 9.941238}` | 0.057231 | 0 | `{"rgb_color_analysis": 0}` |
| V889E02-20261204T213246Z_r01/blarglike | 11.373421 | 11.358461 | `{"rgb_color_analysis": 11.363167}` | 0.055658 | 0 | `{"rgb_color_analysis": 0}` |
| V889E02-20261204T213246Z_r01/cavebots | 11.030237 | 11.192495 | `{"rgb_color_analysis": 11.19265}` | 0.056978 | 0 | `{"rgb_color_analysis": 0}` |
| V889E02-20261204T213246Z_r01/off_line | 20.003123 | 20.001791 | `{"rgb_color_analysis": 19.157884}` | 0.038638 | 0 | `{"rgb_color_analysis": 248}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E02-20261204T213246Z_r01/asteroid_capitalist | 0.0 | 0.0 | 0.0 | 0.0 |
| V889E02-20261204T213246Z_r01/blarglike | 0.0 | 0.0 | 0.0 | 0.0 |
| V889E02-20261204T213246Z_r01/cavebots | 0.0 | 0.0 | 0.0 | 0.0 |
| V889E02-20261204T213246Z_r01/off_line | 0.0 | 0.0 | 0.0 | 0.0 |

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

- Total: `131.312 MiB` (137690708 bytes)
- Bytes by category: `{"other": 2348, "recording": 0, "run_metadata": 12324167, "screenshots": 48421062, "trace": 76943131}`
- Instrumentation total / mean per decision: `1.733873 s` / `0.289172 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E01 | 300.0 | 300.0 | historical_context | False | 0.03703907472613459 | 0.02787320831554986 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.10404371695831555 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
