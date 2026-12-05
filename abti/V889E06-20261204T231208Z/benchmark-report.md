# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E06` / `V889E06-20261204T231208Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 180.0 | 0.03125 | 300.0 | 29 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 30 | 0 | 0 |
| cavebots | complete | 122.0 | 0.20333333333333334 | 300.0 | 28 | 0 | 0 |
| off_line | complete | 36.0 | 0.046094750320102434 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.07016952091335894 | 0.07016952091335894 | 0.07016952091335894 | 0.07016952091335894 | None |
| asteroid_capitalist | raw_score | 1 | 180.0 | 180.0 | 180.0 | 180.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.03125 | 0.03125 | 0.03125 | 0.03125 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 122.0 | 122.0 | 122.0 | 122.0 | None |
| cavebots | normalized_score | 1 | 0.20333333333333334 | 0.20333333333333334 | 0.20333333333333334 | 0.20333333333333334 | None |
| off_line | raw_score | 1 | 36.0 | 36.0 | 36.0 | 36.0 | None |
| off_line | normalized_score | 1 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6017}`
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
- score_resets: `[{"from": 180.0, "time_s": 93.82, "to": 0.0}, {"from": 160.0, "time_s": 292.887, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1404`
- held_input_control_s: `113.5386269999997`
- dispatch_rate_hz: `4.686221740397334`
- dispatched_actions: `600`
- completed_actions: `556`
- cancelled_actions: `563`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3996, "uncertain": 298.20050000000003}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3996`
- longest_lifecycle_without_input_s: `1.0002`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 1.0, "time_s": 40.278, "to": 0.0}, {"from": 1.0, "time_s": 74.513, "to": 0.0}, {"from": 1.0, "time_s": 111.821, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1343`
- held_input_control_s: `37.885436999999996`
- dispatch_rate_hz: `4.482642028490644`
- dispatched_actions: `671`
- completed_actions: `670`
- cancelled_actions: `817`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.60010000000005}`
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
- score_resets: `[{"from": 122.0, "time_s": 225.717, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1275`
- held_input_control_s: `165.63693800000013`
- dispatch_rate_hz: `4.255672811858206`
- dispatched_actions: `532`
- completed_actions: `413`
- cancelled_actions: `538`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4004, "title": 4.2006}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2006`
- longest_lifecycle_without_input_s: `1.2003`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `11`
- score_resets: `[{"from": 25.0, "time_s": 19.044, "to": 1.0}, {"from": 14.0, "time_s": 52.108, "to": 5.0}, {"from": 12.0, "time_s": 84.167, "to": 3.0}, {"from": 3.0, "time_s": 111.22, "to": 2.0}, {"from": 8.0, "time_s": 131.257, "to": 0.0}, {"from": 6.0, "time_s": 172.335, "to": 3.0}, {"from": 4.0, "time_s": 193.377, "to": 2.0}, {"from": 36.0, "time_s": 218.426, "to": 4.0}, {"from": 14.0, "time_s": 233.455, "to": 2.0}, {"from": 4.0, "time_s": 265.517, "to": 1.0}, {"from": 6.0, "time_s": 295.576, "to": 1.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1479`
- held_input_control_s: `368.57432099999954`
- dispatch_rate_hz: `4.936565632290947`
- dispatched_actions: `319`
- completed_actions: `327`
- cancelled_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.07016952091335894**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2285, "mean": 0.011822, "p95": 0.025985}, "decision_latency_s": {"count": 5996, "mean": 0.007489, "p95": 0.016913}, "observation_to_action_latency_s": {"count": 1960, "mean": 0.262495, "p95": 0.315454}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.053025, "p95": 0.106679}}` |
| effective_actions | `1966` |
| effective_actions_per_s | `1.638333` |
| model_calls | `118` |
| tokens | `{"completion_tokens": 33910, "prompt_tokens": 1870716, "total_tokens": 1904626}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"lifecycle_recovery": 1, "minimal_coaching": 1, "rejection_investigation": 1, "strategy_reassessment": 25}` |
| asteroid_capitalist strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 25}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "strategy_reassessment": 26}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 26}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"lifecycle_recovery": 1, "minimal_coaching": 1, "rejection_investigation": 1, "strategy_reassessment": 24}` |
| cavebots strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 24}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 14, "minimal_coaching": 1, "strategy_reassessment": 15}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 14}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 15}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E06-20261204T231208Z_r01/asteroid_capitalist | 9.94499 | 9.944308 | `{"rgb_color_analysis": 9.944298}` | 0.060862 | 0 | `{"rgb_color_analysis": 0}` |
| V889E06-20261204T231208Z_r01/blarglike | 11.296306 | 11.27175 | `{"rgb_color_analysis": 11.273463}` | 0.055567 | 0 | `{"rgb_color_analysis": 0}` |
| V889E06-20261204T231208Z_r01/cavebots | 11.32724 | 11.469697 | `{"rgb_color_analysis": 11.469837}` | 0.055275 | 0 | `{"rgb_color_analysis": 0}` |
| V889E06-20261204T231208Z_r01/off_line | 19.999289 | 19.997955 | `{"rgb_color_analysis": 19.170887}` | 0.022043 | 0 | `{"rgb_color_analysis": 244}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E06-20261204T231208Z_r01/asteroid_capitalist | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889E06-20261204T231208Z_r01/blarglike | 0.1 | 0.1 | 0.0 | 0.0 |
| V889E06-20261204T231208Z_r01/cavebots | 0.09333333333333334 | 0.09333333333333334 | 0.0 | 0.0 |
| V889E06-20261204T231208Z_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 0.0 | 0.0 |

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

- Total: `145.224 MiB` (152277948 bytes)
- Bytes by category: `{"other": 2351, "recording": 0, "run_metadata": 14292652, "screenshots": 50341833, "trace": 87641112}`
- Instrumentation total / mean per decision: `2.002478 s` / `0.333969 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E05 | 300.0 | 300.0 | historical_context | False | 0.06935457124057476 | 0.0008149496727841848 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.09878647908664105 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
