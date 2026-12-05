# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E01` / `V889R01B-20261205T060500Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 0.0 | 0.0 | 300.0 | 0 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 0 | 0 | 0 |
| cavebots | error | N/A | None | 0.0 | 0 | 1 | 0 |
| off_line | complete | 29.0 | 0.03713188220230474 | 300.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.009282970550576185 | 0.009282970550576185 | 0.009282970550576185 | 0.009282970550576185 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 0 | None | None | None | None | None |
| cavebots | normalized_score | 0 | None | None | None | None | None |
| off_line | raw_score | 1 | 29.0 | 29.0 | 29.0 | 29.0 | None |
| off_line | normalized_score | 1 | 0.03713188220230474 | 0.03713188220230474 | 0.03713188220230474 | 0.03713188220230474 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.61960000000005}`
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
- physical_inputs: `1419`
- held_input_control_s: `0.0`
- dispatch_rate_hz: `4.736005254662912`
- dispatched_actions: `1369`
- completed_actions: `1344`
- cancelled_actions: `26`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3859000000000001, "uncertain": 298.20450000000005}`
- lifecycle_state_percent: `{"title": 0.46, "uncertain": 99.54}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3859000000000001`
- longest_lifecycle_without_input_s: `1.1982000000000002`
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
- physical_inputs: `2992`
- held_input_control_s: `108.80179599999941`
- dispatch_rate_hz: `9.986968874837109`
- dispatched_actions: `1483`
- completed_actions: `1457`
- cancelled_actions: `26`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `N/A`
- lifecycle_state_percent: `N/A`
- lifecycle_transitions: `N/A`
- active_gameplay_s: `N/A`
- lifecycle_owned_s: `N/A`
- longest_lifecycle_without_input_s: `N/A`
- cpu_suppressed_by_lifecycle: `N/A`
- recovery: `N/A`
- recognized_signatures: `N/A`
- action_rejections: `N/A`
- time_to_first_active_s: `N/A`
- death_count: `N/A`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `N/A`
- held_input_control_s: `N/A`
- dispatch_rate_hz: `N/A`
- dispatched_actions: `N/A`
- completed_actions: `N/A`
- cancelled_actions: `N/A`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 294.77360000000004, "title": 4.790299999999999}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.4, "title": 1.6}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.790299999999999`
- longest_lifecycle_without_input_s: `1.201`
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
- physical_inputs: `1434`
- held_input_control_s: `392.7539229999998`
- dispatch_rate_hz: `4.7869586422128965`
- dispatched_actions: `300`
- completed_actions: `300`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.009282970550576185**; scoring coverage `{'scored': 3, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 3152, "mean": 0.008816, "p95": 0.022132}, "decision_latency_s": {"count": 4497, "mean": 0.007062, "p95": 0.016553}, "observation_to_action_latency_s": {"count": 3101, "mean": 0.219741, "p95": 0.400242}, "screenshot_capture_latency_s": {"count": 4497, "mean": 0.139797, "p95": 0.239241}}` |
| effective_actions | `3101` |
| effective_actions_per_s | `3.445556` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `1` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `900.0` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R01B-20261205T060500Z_r01/asteroid_capitalist | 4.993014 | 4.999025 | `{"rgb_color_analysis": 4.998775}` | 0.024145 | 0 | `{"rgb_color_analysis": 0}` |
| V889R01B-20261205T060500Z_r01/blarglike | 4.995463 | 5.000985 | `{"rgb_color_analysis": 5.001092}` | 0.021002 | 0 | `{"rgb_color_analysis": 0}` |
| V889R01B-20261205T060500Z_r01/off_line | 4.996784 | 5.000603 | `{"rgb_color_analysis": 5.000667}` | 0.199816 | 0 | `{"rgb_color_analysis": 0}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R01B-20261205T060500Z_r01/asteroid_capitalist | 0.0 | 0.0 | 0.0 | 0.0 |
| V889R01B-20261205T060500Z_r01/blarglike | 0.0 | 0.0 | 0.0 | 0.0 |
| V889R01B-20261205T060500Z_r01/off_line | 0.0 | 0.0 | 0.0 | 0.0 |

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

- Total: `128.549 MiB` (134793027 bytes)
- Bytes by category: `{"other": 1761, "recording": 0, "run_metadata": 9314959, "screenshots": 71370729, "trace": 54105578}`
- Instrumentation total / mean per decision: `1.764577 s` / `0.39239 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E14 | 300.0 | 300.0 | incomplete_current_run | False | 0.06524543409446579 | -0.055962463543889604 |
| V8.1b | 300.0 | 300.0 | incomplete_current_run | False | 0.168956 | -0.1596730294494238 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
