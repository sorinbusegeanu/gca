# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E08` / `V889E08-20261204T234159Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | partial | 0.0 | 0.0 | 31.007 | 2 | 1 | 0 |
| blarglike | partial | 2.0 | 0.0011098779134295228 | 65.406 | 3 | 1 | 0 |
| cavebots | partial | 27.0 | 0.045 | 40.406 | 2 | 1 | 0 |
| off_line | partial | 25.0 | 0.03201024327784891 | 49.203 | 5 | 1 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.01953003029781961 | 0.01953003029781961 | 0.01953003029781961 | 0.01953003029781961 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 27.0 | 27.0 | 27.0 | 27.0 | None |
| cavebots | normalized_score | 1 | 0.045 | 0.045 | 0.045 | 0.045 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 30.8005}`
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
- physical_inputs: `170`
- held_input_control_s: `4.460211999999994`
- dispatch_rate_hz: `5.519390918978588`
- dispatched_actions: `71`
- completed_actions: `62`
- cancelled_actions: `78`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3999, "uncertain": 63.79950000000001}`
- lifecycle_state_percent: `{"title": 2.15, "uncertain": 97.85}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3999`
- longest_lifecycle_without_input_s: `0.999`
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
- physical_inputs: `273`
- held_input_control_s: `7.557489000000008`
- dispatch_rate_hz: `4.187155096519293`
- dispatched_actions: `136`
- completed_actions: `135`
- cancelled_actions: `185`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 40.1998}`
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
- physical_inputs: `182`
- held_input_control_s: `9.04924500000001`
- dispatch_rate_hz: `4.527385708386609`
- dispatched_actions: `90`
- completed_actions: `60`
- cancelled_actions: `115`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 44.7999, "title": 4.1994}`
- lifecycle_state_percent: `{"recovery_exhausted": 91.43, "title": 8.57}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1994`
- longest_lifecycle_without_input_s: `1.2004000000000001`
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
- physical_inputs: `213`
- held_input_control_s: `55.88118600000001`
- dispatch_rate_hz: `4.347000875522712`
- dispatched_actions: `47`
- completed_actions: `47`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.01953003029781961**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 383, "mean": 0.011928, "p95": 0.024853}, "decision_latency_s": {"count": 926, "mean": 0.006783, "p95": 0.013902}, "observation_to_action_latency_s": {"count": 304, "mean": 0.263712, "p95": 0.309336}, "screenshot_capture_latency_s": {"count": 930, "mean": 0.057623, "p95": 0.100554}}` |
| effective_actions | `304` |
| effective_actions_per_s | `1.634215` |
| model_calls | `12` |
| tokens | `{"completion_tokens": 8559, "prompt_tokens": 159238, "total_tokens": 167797}` |
| execution_errors | `4` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `186.022` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 1, "objective_understanding": 1}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 1, "objective_understanding": 1}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 3, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 3}, "objective_understanding": {"completed": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E08-20261204T234159Z_r01/asteroid_capitalist | 9.966056 | 10.006992 | `{"rgb_color_analysis": 10.006716}` | 0.051513 | 0 | `{"rgb_color_analysis": 0}` |
| V889E08-20261204T234159Z_r01/blarglike | 11.304297 | 11.201371 | `{"rgb_color_analysis": 11.214311}` | 0.056987 | 0 | `{"rgb_color_analysis": 0}` |
| V889E08-20261204T234159Z_r01/cavebots | 11.391096 | 12.33378 | `{"rgb_color_analysis": 12.337025}` | 0.051711 | 0 | `{"rgb_color_analysis": 0}` |
| V889E08-20261204T234159Z_r01/off_line | 20.021945 | 20.007428 | `{"rgb_color_analysis": 19.173683}` | 0.050225 | 0 | `{"rgb_color_analysis": 37}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E08-20261204T234159Z_r01/asteroid_capitalist | 0.06450131153300635 | 0.06450131153300635 | 0.0 | 0.0 |
| V889E08-20261204T234159Z_r01/blarglike | 0.045867603564169086 | 0.045867603564169086 | 0.0 | 0.0 |
| V889E08-20261204T234159Z_r01/cavebots | 0.04949726101473549 | 0.04949726101473549 | 0.0 | 0.0 |
| V889E08-20261204T234159Z_r01/off_line | 0.10162082999148574 | 0.10162082999148574 | 0.0 | 0.0 |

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

- Total: `62.131 MiB` (65149430 bytes)
- Bytes by category: `{"other": 2347, "recording": 0, "run_metadata": 2232213, "screenshots": 50250372, "trace": 12664498}`
- Instrumentation total / mean per decision: `0.2868 s` / `0.30972 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E07 | 300.0 | 300.0 | incomplete_reference | False | 0.022036918480580453 | -0.0025068881827608434 |
| V8.1b | 300.0 | 300.0 | incomplete_current_run | False | 0.168956 | -0.1494259697021804 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
