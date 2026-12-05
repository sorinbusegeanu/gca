# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E08` / `V889R08-20261205T032434Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 170.0 | 0.029513888888888888 | 300.0 | 23 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 14 | 0 | 0 |
| cavebots | complete | 169.0 | 0.2816666666666667 | 300.0 | 22 | 0 | 0 |
| off_line | complete | 36.0 | 0.046094750320102434 | 300.0 | 24 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0893188264689145 | 0.0893188264689145 | 0.0893188264689145 | 0.0893188264689145 | None |
| asteroid_capitalist | raw_score | 1 | 170.0 | 170.0 | 170.0 | 170.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.029513888888888888 | 0.029513888888888888 | 0.029513888888888888 | 0.029513888888888888 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 169.0 | 169.0 | 169.0 | 169.0 | None |
| cavebots | normalized_score | 1 | 0.2816666666666667 | 0.2816666666666667 | 0.2816666666666667 | 0.2816666666666667 | None |
| off_line | raw_score | 1 | 36.0 | 36.0 | 36.0 | 36.0 | None |
| off_line | normalized_score | 1 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.60020000000003}`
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
- score_resets: `[{"from": 100.0, "time_s": 94.906, "to": 0.0}, {"from": 140.0, "time_s": 172.72, "to": 0.0}, {"from": 170.0, "time_s": 294.96, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1326`
- held_input_control_s: `112.56934799999986`
- dispatch_rate_hz: `4.42589824706392`
- dispatched_actions: `564`
- completed_actions: `510`
- cancelled_actions: `548`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4007, "uncertain": 298.1995}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4007`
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
- score_resets: `[{"from": 1.0, "time_s": 75.729, "to": 0.0}, {"from": 1.0, "time_s": 153.301, "to": 0.0}, {"from": 1.0, "time_s": 230.877, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1237`
- held_input_control_s: `34.876346999999775`
- dispatch_rate_hz: `4.128835695036252`
- dispatched_actions: `618`
- completed_actions: `617`
- cancelled_actions: `876`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6009}`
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
- physical_inputs: `1490`
- held_input_control_s: `158.98276200000012`
- dispatch_rate_hz: `4.973282790539013`
- dispatched_actions: `586`
- completed_actions: `393`
- cancelled_actions: `699`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.3996, "title": 4.2002999999999995}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2002999999999995`
- longest_lifecycle_without_input_s: `1.2001999999999997`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 36.0, "time_s": 80.156, "to": 1.0}, {"from": 18.0, "time_s": 193.378, "to": 1.0}, {"from": 26.0, "time_s": 265.519, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1553`
- held_input_control_s: `406.13850100000025`
- dispatch_rate_hz: `5.183579834305685`
- dispatched_actions: `305`
- completed_actions: `306`
- cancelled_actions: `2`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.0893188264689145**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2320, "mean": 0.011884, "p95": 0.025611}, "decision_latency_s": {"count": 5996, "mean": 0.007784, "p95": 0.017234}, "observation_to_action_latency_s": {"count": 1826, "mean": 0.265161, "p95": 0.31056}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.056796, "p95": 0.103239}}` |
| effective_actions | `1826` |
| effective_actions_per_s | `1.521667` |
| model_calls | `83` |
| tokens | `{"completion_tokens": 40272, "prompt_tokens": 1229267, "total_tokens": 1269539}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 7, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 14}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 7}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 14}}` |
| blarglike strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 4}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 4}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 7, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 12}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 7}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 12}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 4, "lifecycle_recovery": 14, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 3}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 4}, "lifecycle_recovery": {"completed": 14}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R08-20261205T032434Z_r01/asteroid_capitalist | 9.970272 | 9.972504 | `{"rgb_color_analysis": 9.972696}` | 0.064312 | 0 | `{"rgb_color_analysis": 0}` |
| V889R08-20261205T032434Z_r01/blarglike | 11.324191 | 11.302248 | `{"rgb_color_analysis": 11.303147}` | 0.055265 | 0 | `{"rgb_color_analysis": 0}` |
| V889R08-20261205T032434Z_r01/cavebots | 11.651327 | 11.736703 | `{"rgb_color_analysis": 11.737281}` | 0.051584 | 0 | `{"rgb_color_analysis": 0}` |
| V889R08-20261205T032434Z_r01/off_line | 19.999438 | 19.998118 | `{"rgb_color_analysis": 19.154278}` | 0.037222 | 0 | `{"rgb_color_analysis": 249}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R08-20261205T032434Z_r01/asteroid_capitalist | 0.07666666666666666 | 0.07666666666666666 | 0.0 | 0.0 |
| V889R08-20261205T032434Z_r01/blarglike | 0.04666666666666667 | 0.04666666666666667 | 0.0 | 0.0 |
| V889R08-20261205T032434Z_r01/cavebots | 0.07333333333333333 | 0.07333333333333333 | 0.0 | 0.0 |
| V889R08-20261205T032434Z_r01/off_line | 0.08 | 0.08 | 0.0 | 0.0 |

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

- Total: `138.806 MiB` (145548226 bytes)
- Bytes by category: `{"other": 2346, "recording": 0, "run_metadata": 13902252, "screenshots": 44579953, "trace": 87063675}`
- Instrumentation total / mean per decision: `1.941477 s` / `0.323795 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E07 | 300.0 | 300.0 | historical_context | False | 0.10954769970835111 | -0.020228873239436618 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.0796371735310855 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
