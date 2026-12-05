# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E07` / `V889E07-20261204T233721Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | partial | 0.0 | 0.0 | 32.808 | 2 | 1 | 0 |
| blarglike | partial | 1.0 | 0.0 | 67.407 | 3 | 1 | 0 |
| cavebots | partial | 26.0 | 0.043333333333333335 | 39.605 | 2 | 1 | 0 |
| off_line | partial | 35.0 | 0.04481434058898848 | 49.202 | 4 | 1 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.022036918480580453 | 0.022036918480580453 | 0.022036918480580453 | 0.022036918480580453 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 26.0 | 26.0 | 26.0 | 26.0 | None |
| cavebots | normalized_score | 1 | 0.043333333333333335 | 0.043333333333333335 | 0.043333333333333335 | 0.043333333333333335 | None |
| off_line | raw_score | 1 | 35.0 | 35.0 | 35.0 | 35.0 | None |
| off_line | normalized_score | 1 | 0.04481434058898848 | 0.04481434058898848 | 0.04481434058898848 | 0.04481434058898848 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 32.600100000000005}`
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
- physical_inputs: `201`
- held_input_control_s: `2.5692409999999968`
- dispatch_rate_hz: `6.165625258818223`
- dispatched_actions: `80`
- completed_actions: `67`
- cancelled_actions: `94`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 0.7995999999999999, "uncertain": 66.3999}`
- lifecycle_state_percent: `{"title": 1.19, "uncertain": 98.81}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0.7995999999999999`
- longest_lifecycle_without_input_s: `0.3998999999999999`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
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
- physical_inputs: `283`
- held_input_control_s: `7.980525999999961`
- dispatch_rate_hz: `4.211340858190909`
- dispatched_actions: `141`
- completed_actions: `140`
- cancelled_actions: `193`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 39.399699999999996}`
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
- physical_inputs: `186`
- held_input_control_s: `11.975842000000002`
- dispatch_rate_hz: `4.720848128285241`
- dispatched_actions: `85`
- completed_actions: `60`
- cancelled_actions: `102`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 44.7995, "title": 4.1997}`
- lifecycle_state_percent: `{"recovery_exhausted": 91.43, "title": 8.57}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1997`
- longest_lifecycle_without_input_s: `1.1997`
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
- physical_inputs: `222`
- held_input_control_s: `60.081550999999976`
- dispatch_rate_hz: `4.530686215285147`
- dispatched_actions: `46`
- completed_actions: `46`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.022036918480580453**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 388, "mean": 0.012212, "p95": 0.025483}, "decision_latency_s": {"count": 941, "mean": 0.006833, "p95": 0.013701}, "observation_to_action_latency_s": {"count": 313, "mean": 0.264046, "p95": 0.309144}, "screenshot_capture_latency_s": {"count": 945, "mean": 0.05692, "p95": 0.102097}}` |
| effective_actions | `313` |
| effective_actions_per_s | `1.655892` |
| model_calls | `11` |
| tokens | `{"completion_tokens": 8922, "prompt_tokens": 136646, "total_tokens": 145568}` |
| execution_errors | `4` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `189.022` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 1, "objective_understanding": 1}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 1, "objective_understanding": 1}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 2, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 2}, "objective_understanding": {"completed": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E07-20261204T233721Z_r01/asteroid_capitalist | 9.980038 | 10.012791 | `{"rgb_color_analysis": 10.010551}` | 0.046918 | 0 | `{"rgb_color_analysis": 0}` |
| V889E07-20261204T233721Z_r01/blarglike | 11.205148 | 11.121342 | `{"rgb_color_analysis": 11.145207}` | 0.055839 | 0 | `{"rgb_color_analysis": 0}` |
| V889E07-20261204T233721Z_r01/cavebots | 11.204522 | 12.217232 | `{"rgb_color_analysis": 12.218358}` | 0.054671 | 0 | `{"rgb_color_analysis": 0}` |
| V889E07-20261204T233721Z_r01/off_line | 20.017536 | 20.00815 | `{"rgb_color_analysis": 19.185302}` | 0.049836 | 0 | `{"rgb_color_analysis": 36}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E07-20261204T233721Z_r01/asteroid_capitalist | 0.06096099125462371 | 0.06096099125462371 | 0.0 | 0.0 |
| V889E07-20261204T233721Z_r01/blarglike | 0.04450583650610769 | 0.04450583650610769 | 0.0 | 0.0 |
| V889E07-20261204T233721Z_r01/cavebots | 0.05049872526169691 | 0.05049872526169691 | 0.0 | 0.0 |
| V889E07-20261204T233721Z_r01/off_line | 0.08129709397014294 | 0.08129709397014294 | 0.0 | 0.0 |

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

- Total: `62.818 MiB` (65869361 bytes)
- Bytes by category: `{"other": 2345, "recording": 0, "run_metadata": 2264782, "screenshots": 50834523, "trace": 12767711}`
- Instrumentation total / mean per decision: `0.289963 s` / `0.308143 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E06 | 300.0 | 300.0 | incomplete_current_run | False | 0.07016952091335894 | -0.04813260243277849 |
| V8.1b | 300.0 | 300.0 | incomplete_current_run | False | 0.168956 | -0.14691908151941954 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
