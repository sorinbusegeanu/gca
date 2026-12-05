# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E03` / `V889E03-20261204T215833Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 130.0 | 0.022569444444444444 | 300.0 | 27 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 29 | 0 | 0 |
| cavebots | complete | 122.0 | 0.20333333333333334 | 300.0 | 29 | 0 | 0 |
| off_line | complete | 43.0 | 0.05505761843790013 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.07024009905391948 | 0.07024009905391948 | 0.07024009905391948 | 0.07024009905391948 | None |
| asteroid_capitalist | raw_score | 1 | 130.0 | 130.0 | 130.0 | 130.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 122.0 | 122.0 | 122.0 | 122.0 | None |
| cavebots | normalized_score | 1 | 0.20333333333333334 | 0.20333333333333334 | 0.20333333333333334 | 0.20333333333333334 | None |
| off_line | raw_score | 1 | 43.0 | 43.0 | 43.0 | 43.0 | None |
| off_line | normalized_score | 1 | 0.05505761843790013 | 0.05505761843790013 | 0.05505761843790013 | 0.05505761843790013 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.5994}`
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
- score_resets: `[{"from": 80.0, "time_s": 86.718, "to": 0.0}, {"from": 130.0, "time_s": 180.544, "to": 0.0}, {"from": 130.0, "time_s": 244.085, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1510`
- held_input_control_s: `141.82937100000012`
- dispatch_rate_hz: `5.040063498124495`
- dispatched_actions: `611`
- completed_actions: `567`
- cancelled_actions: `573`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3995000000000002, "uncertain": 298.20070000000004}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3995000000000002`
- longest_lifecycle_without_input_s: `0.9998`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `8`
- score_resets: `[{"from": 1.0, "time_s": 56.398, "to": 0.0}, {"from": 1.0, "time_s": 90.661, "to": 0.0}, {"from": 1.0, "time_s": 131.957, "to": 0.0}, {"from": 1.0, "time_s": 162.157, "to": 0.0}, {"from": 1.0, "time_s": 193.415, "to": 0.0}, {"from": 1.0, "time_s": 233.707, "to": 0.0}, {"from": 1.0, "time_s": 262.897, "to": 0.0}, {"from": 1.0, "time_s": 299.114, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1352`
- held_input_control_s: `38.23883800000023`
- dispatch_rate_hz: `4.512680565633801`
- dispatched_actions: `676`
- completed_actions: `676`
- cancelled_actions: `817`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6004}`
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
- score_resets: `[{"from": 122.0, "time_s": 235.705, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1279`
- held_input_control_s: `206.56773100000015`
- dispatch_rate_hz: `4.269019667530484`
- dispatched_actions: `503`
- completed_actions: `432`
- cancelled_actions: `450`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4006, "title": 4.1998}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1998`
- longest_lifecycle_without_input_s: `1.2000000000000002`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `8`
- score_resets: `[{"from": 25.0, "time_s": 30.061, "to": 1.0}, {"from": 12.0, "time_s": 92.181, "to": 5.0}, {"from": 8.0, "time_s": 111.22, "to": 2.0}, {"from": 8.0, "time_s": 137.271, "to": 0.0}, {"from": 6.0, "time_s": 205.397, "to": 2.0}, {"from": 2.0, "time_s": 234.45, "to": 1.0}, {"from": 1.0, "time_s": 273.524, "to": 0.0}, {"from": 43.0, "time_s": 298.573, "to": 3.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1425`
- held_input_control_s: `369.8512099999999`
- dispatch_rate_hz: `4.756335438804488`
- dispatched_actions: `310`
- completed_actions: `312`
- cancelled_actions: `7`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.07024009905391948**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2213, "mean": 0.012712, "p95": 0.026614}, "decision_latency_s": {"count": 5996, "mean": 0.0079, "p95": 0.018243}, "observation_to_action_latency_s": {"count": 1986, "mean": 0.263841, "p95": 0.314141}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.053606, "p95": 0.104267}}` |
| effective_actions | `1987` |
| effective_actions_per_s | `1.655833` |
| model_calls | `116` |
| tokens | `{"completion_tokens": 36730, "prompt_tokens": 1866343, "total_tokens": 1903073}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"lifecycle_recovery": 1, "minimal_coaching": 1, "rejection_investigation": 1, "strategy_reassessment": 23}` |
| asteroid_capitalist strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 23}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 3, "minimal_coaching": 2, "rejection_investigation": 1, "strategy_reassessment": 23}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 3}, "minimal_coaching": {"completed": 2}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 23}}` |
| cavebots strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "strategy_reassessment": 25}` |
| cavebots strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 25}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 15, "minimal_coaching": 1, "strategy_reassessment": 14}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 15}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 14}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E03-20261204T215833Z_r01/asteroid_capitalist | 9.971781 | 9.980644 | `{"rgb_color_analysis": 9.989389}` | 0.065368 | 0 | `{"rgb_color_analysis": 0}` |
| V889E03-20261204T215833Z_r01/blarglike | 11.230663 | 11.225485 | `{"rgb_color_analysis": 11.229105}` | 0.056192 | 0 | `{"rgb_color_analysis": 0}` |
| V889E03-20261204T215833Z_r01/cavebots | 11.580394 | 11.751908 | `{"rgb_color_analysis": 11.751793}` | 0.053424 | 0 | `{"rgb_color_analysis": 0}` |
| V889E03-20261204T215833Z_r01/off_line | 20.003912 | 20.002257 | `{"rgb_color_analysis": 19.172709}` | 0.021682 | 0 | `{"rgb_color_analysis": 244}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E03-20261204T215833Z_r01/asteroid_capitalist | 0.09 | 0.09 | 0.0 | 0.0 |
| V889E03-20261204T215833Z_r01/blarglike | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889E03-20261204T215833Z_r01/cavebots | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889E03-20261204T215833Z_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 0.0 | 0.0 |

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

- Total: `140.577 MiB` (147406080 bytes)
- Bytes by category: `{"other": 2351, "recording": 0, "run_metadata": 14311504, "screenshots": 47319082, "trace": 85773143}`
- Instrumentation total / mean per decision: `1.957812 s` / `0.32652 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E02 | 300.0 | 300.0 | historical_context | False | 0.06491228304168445 | 0.0053278160122350315 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.09871590094608051 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
