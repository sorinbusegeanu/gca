# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E01` / `V889E01-20261204T210704Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 610.0 | 0.10590277777777778 | 300.0 | 0 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 0 | 0 | 0 |
| cavebots | complete | 0.0 | 0.0 | 300.0 | 0 | 0 | 0 |
| off_line | complete | 33.0 | 0.04225352112676056 | 300.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.03703907472613459 | 0.03703907472613459 | 0.03703907472613459 | 0.03703907472613459 | None |
| asteroid_capitalist | raw_score | 1 | 610.0 | 610.0 | 610.0 | 610.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.10590277777777778 | 0.10590277777777778 | 0.10590277777777778 | 0.10590277777777778 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| off_line | raw_score | 1 | 33.0 | 33.0 | 33.0 | 33.0 | None |
| off_line | normalized_score | 1 | 0.04225352112676056 | 0.04225352112676056 | 0.04225352112676056 | 0.04225352112676056 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6451}`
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
- physical_inputs: `3349`
- held_input_control_s: `86.05634400000073`
- dispatch_rate_hz: `11.176555198132723`
- dispatched_actions: `1433`
- completed_actions: `952`
- cancelled_actions: `481`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3941, "uncertain": 298.2147}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3941`
- longest_lifecycle_without_input_s: `1.2046999999999999`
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
- physical_inputs: `2980`
- held_input_control_s: `108.79349299999953`
- dispatch_rate_hz: `9.946303312853296`
- dispatched_actions: `1481`
- completed_actions: `1463`
- cancelled_actions: `18`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6113}`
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
- physical_inputs: `2317`
- held_input_control_s: `52.11941299999978`
- dispatch_rate_hz: `7.733353181271867`
- dispatched_actions: `1422`
- completed_actions: `1108`
- cancelled_actions: `317`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 294.79100000000005, "title": 4.7909}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.4, "title": 1.6}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.7909`
- longest_lifecycle_without_input_s: `1.2006000000000001`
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
- physical_inputs: `1437`
- held_input_control_s: `389.0967540000004`
- dispatch_rate_hz: `4.79668497996708`
- dispatched_actions: `300`
- completed_actions: `300`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.03703907472613459**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 4638, "mean": 0.006762, "p95": 0.018926}, "decision_latency_s": {"count": 5996, "mean": 0.008203, "p95": 0.014764}, "observation_to_action_latency_s": {"count": 3823, "mean": 0.22607, "p95": 0.400318}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.131769, "p95": 0.230787}}` |
| effective_actions | `3823` |
| effective_actions_per_s | `3.185833` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E01-20261204T210704Z_r01/asteroid_capitalist | 4.990741 | 4.998327 | `{"rgb_color_analysis": 4.998335}` | 0.025284 | 0 | `{"rgb_color_analysis": 0}` |
| V889E01-20261204T210704Z_r01/blarglike | 4.99598 | 5.000557 | `{"rgb_color_analysis": 5.000732}` | 0.021502 | 0 | `{"rgb_color_analysis": 0}` |
| V889E01-20261204T210704Z_r01/cavebots | 4.950599 | 4.999501 | `{"rgb_color_analysis": 5.000763}` | 0.051894 | 0 | `{"rgb_color_analysis": 0}` |
| V889E01-20261204T210704Z_r01/off_line | 4.998309 | 5.000139 | `{"rgb_color_analysis": 5.000206}` | 0.199974 | 0 | `{"rgb_color_analysis": 0}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E01-20261204T210704Z_r01/asteroid_capitalist | 0.0 | 0.0 | 0.0 | 0.0 |
| V889E01-20261204T210704Z_r01/blarglike | 0.0 | 0.0 | 0.0 | 0.0 |
| V889E01-20261204T210704Z_r01/cavebots | 0.0 | 0.0 | 0.0 | 0.0 |
| V889E01-20261204T210704Z_r01/off_line | 0.0 | 0.0 | 0.0 | 0.0 |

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

- Total: `146.074 MiB` (153170044 bytes)
- Bytes by category: `{"other": 2339, "recording": 0, "run_metadata": 12387096, "screenshots": 65510340, "trace": 75270269}`
- Instrumentation total / mean per decision: `2.357516 s` / `0.393181 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.8-C | 300.0 | 300.0 | historical_context | False | 0.03433905807559739 | 0.0027000166505372 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.1319169252738654 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
