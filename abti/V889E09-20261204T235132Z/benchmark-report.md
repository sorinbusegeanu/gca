# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E09` / `V889E09-20261204T235132Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | partial | 30.0 | 0.005208333333333333 | 37.406 | 2 | 1 | 0 |
| blarglike | partial | 1.0 | 0.0 | 66.207 | 3 | 1 | 0 |
| cavebots | partial | 24.0 | 0.04 | 37.206 | 2 | 1 | 0 |
| off_line | partial | 30.0 | 0.03841229193341869 | 56.403 | 5 | 1 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.020905156316688007 | 0.020905156316688007 | 0.020905156316688007 | 0.020905156316688007 | None |
| asteroid_capitalist | raw_score | 1 | 30.0 | 30.0 | 30.0 | 30.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.005208333333333333 | 0.005208333333333333 | 0.005208333333333333 | 0.005208333333333333 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 24.0 | 24.0 | 24.0 | 24.0 | None |
| cavebots | normalized_score | 1 | 0.04 | 0.04 | 0.04 | 0.04 | None |
| off_line | raw_score | 1 | 30.0 | 30.0 | 30.0 | 30.0 | None |
| off_line | normalized_score | 1 | 0.03841229193341869 | 0.03841229193341869 | 0.03841229193341869 | 0.03841229193341869 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 37.2003}`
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
- physical_inputs: `218`
- held_input_control_s: `3.8105689999999948`
- dispatch_rate_hz: `5.860167794345744`
- dispatched_actions: `92`
- completed_actions: `76`
- cancelled_actions: `108`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3999, "uncertain": 64.6}`
- lifecycle_state_percent: `{"title": 2.12, "uncertain": 97.88}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3999`
- longest_lifecycle_without_input_s: `1.0`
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
- physical_inputs: `267`
- held_input_control_s: `7.3695350000000115`
- dispatch_rate_hz: `4.045460674940417`
- dispatched_actions: `133`
- completed_actions: `132`
- cancelled_actions: `192`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 36.999}`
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
- held_input_control_s: `8.976821999999995`
- dispatch_rate_hz: `4.594718776183139`
- dispatched_actions: `80`
- completed_actions: `50`
- cancelled_actions: `105`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 52.0004, "title": 4.2004}`
- lifecycle_state_percent: `{"recovery_exhausted": 92.53, "title": 7.47}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2004`
- longest_lifecycle_without_input_s: `1.2001`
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
- physical_inputs: `270`
- held_input_control_s: `68.73012700000004`
- dispatch_rate_hz: `4.804202075415296`
- dispatched_actions: `56`
- completed_actions: `56`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.020905156316688007**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 406, "mean": 0.010095, "p95": 0.022188}, "decision_latency_s": {"count": 982, "mean": 0.006695, "p95": 0.01377}, "observation_to_action_latency_s": {"count": 314, "mean": 0.256781, "p95": 0.307718}, "screenshot_capture_latency_s": {"count": 986, "mean": 0.050248, "p95": 0.100883}}` |
| effective_actions | `314` |
| effective_actions_per_s | `1.592114` |
| model_calls | `12` |
| tokens | `{"completion_tokens": 8749, "prompt_tokens": 146896, "total_tokens": 155645}` |
| execution_errors | `4` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `197.222` |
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
| V889E09-20261204T235132Z_r01/asteroid_capitalist | 9.967415 | 10.00466 | `{"rgb_color_analysis": 10.00292}` | 0.04273 | 0 | `{"rgb_color_analysis": 0}` |
| V889E09-20261204T235132Z_r01/blarglike | 11.348723 | 11.284857 | `{"rgb_color_analysis": 11.296424}` | 0.055012 | 0 | `{"rgb_color_analysis": 0}` |
| V889E09-20261204T235132Z_r01/cavebots | 11.348286 | 12.438725 | `{"rgb_color_analysis": 12.439239}` | 0.053067 | 0 | `{"rgb_color_analysis": 0}` |
| V889E09-20261204T235132Z_r01/off_line | 20.013273 | 20.002772 | `{"rgb_color_analysis": 19.167435}` | 0.032972 | 0 | `{"rgb_color_analysis": 43}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E09-20261204T235132Z_r01/asteroid_capitalist | 0.05346690948238245 | 0.05346690948238245 | 0.0 | 0.0 |
| V889E09-20261204T235132Z_r01/blarglike | 0.04531257869996526 | 0.04531257869996526 | 0.0 | 0.0 |
| V889E09-20261204T235132Z_r01/cavebots | 0.05375473186394208 | 0.05375473186394208 | 0.0 | 0.0 |
| V889E09-20261204T235132Z_r01/off_line | 0.08864745642244992 | 0.08864745642244992 | 0.0 | 0.0 |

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

- Total: `63.246 MiB` (66318429 bytes)
- Bytes by category: `{"other": 2351, "recording": 0, "run_metadata": 2353906, "screenshots": 50411593, "trace": 13550579}`
- Instrumentation total / mean per decision: `0.294954 s` / `0.300361 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E08 | 300.0 | 300.0 | incomplete_reference | False | 0.01953003029781961 | 0.0013751260188683972 |
| V8.1b | 300.0 | 300.0 | incomplete_current_run | False | 0.168956 | -0.14805084368331198 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
