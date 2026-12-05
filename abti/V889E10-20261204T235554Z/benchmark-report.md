# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E10` / `V889E10-20261204T235554Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | partial | 40.0 | 0.006944444444444444 | 35.405 | 2 | 1 | 0 |
| blarglike | partial | 2.0 | 0.0011098779134295228 | 66.606 | 3 | 1 | 0 |
| cavebots | partial | 33.0 | 0.055 | 73.205 | 5 | 1 | 0 |
| off_line | partial | 36.0 | 0.046094750320102434 | 57.402 | 5 | 1 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0272872681694941 | 0.0272872681694941 | 0.0272872681694941 | 0.0272872681694941 | None |
| asteroid_capitalist | raw_score | 1 | 40.0 | 40.0 | 40.0 | 40.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.006944444444444444 | 0.006944444444444444 | 0.006944444444444444 | 0.006944444444444444 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 33.0 | 33.0 | 33.0 | 33.0 | None |
| cavebots | normalized_score | 1 | 0.055 | 0.055 | 0.055 | 0.055 | None |
| off_line | raw_score | 1 | 36.0 | 36.0 | 36.0 | 36.0 | None |
| off_line | normalized_score | 1 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 35.2}`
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
- physical_inputs: `205`
- held_input_control_s: `2.186865999999991`
- dispatch_rate_hz: `5.823863636363636`
- dispatched_actions: `87`
- completed_actions: `71`
- cancelled_actions: `103`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4, "uncertain": 64.99969999999999}`
- lifecycle_state_percent: `{"title": 2.11, "uncertain": 97.89}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4`
- longest_lifecycle_without_input_s: `1.0004`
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
- physical_inputs: `293`
- held_input_control_s: `8.197675999999976`
- dispatch_rate_hz: `4.412670539174123`
- dispatched_actions: `146`
- completed_actions: `145`
- cancelled_actions: `181`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 73.00030000000001}`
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
- physical_inputs: `356`
- held_input_control_s: `15.024819999999995`
- dispatch_rate_hz: `4.876692287565941`
- dispatched_actions: `167`
- completed_actions: `121`
- cancelled_actions: `210`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 53.000099999999996, "title": 4.1994}`
- lifecycle_state_percent: `{"recovery_exhausted": 92.66, "title": 7.34}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1994`
- longest_lifecycle_without_input_s: `1.2002000000000002`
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
- physical_inputs: `261`
- held_input_control_s: `67.91614299999995`
- dispatch_rate_hz: `4.562976949099206`
- dispatched_actions: `56`
- completed_actions: `56`
- cancelled_actions: `1`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.0272872681694941**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 517, "mean": 0.012051, "p95": 0.024281}, "decision_latency_s": {"count": 1159, "mean": 0.007557, "p95": 0.01668}, "observation_to_action_latency_s": {"count": 393, "mean": 0.256789, "p95": 0.3071}, "screenshot_capture_latency_s": {"count": 1163, "mean": 0.047257, "p95": 0.100129}}` |
| effective_actions | `393` |
| effective_actions_per_s | `1.689465` |
| model_calls | `15` |
| tokens | `{"completion_tokens": 9655, "prompt_tokens": 195350, "total_tokens": 205005}` |
| execution_errors | `4` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `232.618` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 1, "objective_understanding": 1}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 2, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 1}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 3, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 3}, "objective_understanding": {"completed": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E10-20261204T235554Z_r01/asteroid_capitalist | 10.001536 | 10.044369 | `{"rgb_color_analysis": 10.042569}` | 0.046566 | 0 | `{"rgb_color_analysis": 0}` |
| V889E10-20261204T235554Z_r01/blarglike | 11.302665 | 11.211189 | `{"rgb_color_analysis": 11.201833}` | 0.054136 | 0 | `{"rgb_color_analysis": 0}` |
| V889E10-20261204T235554Z_r01/cavebots | 11.921334 | 12.427181 | `{"rgb_color_analysis": 12.426643}` | 0.049421 | 0 | `{"rgb_color_analysis": 0}` |
| V889E10-20261204T235554Z_r01/off_line | 19.996054 | 19.983757 | `{"rgb_color_analysis": 19.158471}` | 0.016436 | 0 | `{"rgb_color_analysis": 44}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E10-20261204T235554Z_r01/asteroid_capitalist | 0.05648859542521315 | 0.05648859542521315 | 0.0 | 0.0 |
| V889E10-20261204T235554Z_r01/blarglike | 0.04504126898053829 | 0.04504126898053829 | 0.0 | 0.0 |
| V889E10-20261204T235554Z_r01/cavebots | 0.06830105458827691 | 0.06830105458827691 | 0.0 | 0.0 |
| V889E10-20261204T235554Z_r01/off_line | 0.08710423267274024 | 0.08710423267274024 | 0.0 | 0.0 |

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

- Total: `66.33 MiB` (69552534 bytes)
- Bytes by category: `{"other": 2350, "recording": 0, "run_metadata": 2743313, "screenshots": 50516410, "trace": 16290461}`
- Instrumentation total / mean per decision: `0.366121 s` / `0.315894 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E09 | 300.0 | 300.0 | incomplete_reference | False | 0.020905156316688007 | 0.0063821118528060924 |
| V8.1b | 300.0 | 300.0 | incomplete_current_run | False | 0.168956 | -0.1416687318305059 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
