# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E07` / `V889R07-20261205T030239Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 170.0 | 0.029513888888888888 | 300.0 | 24 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 13 | 0 | 0 |
| cavebots | complete | 226.0 | 0.37666666666666665 | 300.0 | 20 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 24 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.10954769970835111 | 0.10954769970835111 | 0.10954769970835111 | 0.10954769970835111 | None |
| asteroid_capitalist | raw_score | 1 | 170.0 | 170.0 | 170.0 | 170.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.029513888888888888 | 0.029513888888888888 | 0.029513888888888888 | 0.029513888888888888 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 226.0 | 226.0 | 226.0 | 226.0 | None |
| cavebots | normalized_score | 1 | 0.37666666666666665 | 0.37666666666666665 | 0.37666666666666665 | 0.37666666666666665 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6002}`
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
- score_resets: `[{"from": 30.0, "time_s": 84.672, "to": 0.0}, {"from": 120.0, "time_s": 166.542, "to": 0.0}, {"from": 170.0, "time_s": 248.436, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1498`
- held_input_control_s: `137.44605200000007`
- dispatch_rate_hz: `4.999996662218517`
- dispatched_actions: `598`
- completed_actions: `532`
- cancelled_actions: `566`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4003999999999999, "uncertain": 298.19980000000004}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4003999999999999`
- longest_lifecycle_without_input_s: `1.0009`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 1.0, "time_s": 79.551, "to": 0.0}, {"from": 1.0, "time_s": 170.183, "to": 0.0}, {"from": 1.0, "time_s": 250.75, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1223`
- held_input_control_s: `34.34634399999963`
- dispatch_rate_hz: `4.082106754267854`
- dispatched_actions: `611`
- completed_actions: `610`
- cancelled_actions: `883`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6002}`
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
- physical_inputs: `1378`
- held_input_control_s: `189.07696999999976`
- dispatch_rate_hz: `4.599462884203683`
- dispatched_actions: `549`
- completed_actions: `393`
- cancelled_actions: `629`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4005, "title": 4.1996}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1996`
- longest_lifecycle_without_input_s: `1.2001999999999997`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 25.0, "time_s": 95.189, "to": 3.0}, {"from": 6.0, "time_s": 130.258, "to": 0.0}, {"from": 4.0, "time_s": 269.525, "to": 0.0}, {"from": 24.0, "time_s": 280.545, "to": 4.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1453`
- held_input_control_s: `378.47986199999986`
- dispatch_rate_hz: `4.849798114219588`
- dispatched_actions: `306`
- completed_actions: `307`
- cancelled_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.10954769970835111**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2286, "mean": 0.012243, "p95": 0.026583}, "decision_latency_s": {"count": 5996, "mean": 0.007961, "p95": 0.017901}, "observation_to_action_latency_s": {"count": 1841, "mean": 0.266669, "p95": 0.315603}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.057363, "p95": 0.104572}}` |
| effective_actions | `1842` |
| effective_actions_per_s | `1.535` |
| model_calls | `81` |
| tokens | `{"completion_tokens": 44510, "prompt_tokens": 1177172, "total_tokens": 1221682}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 16}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 16}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 3}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 7, "lifecycle_recovery": 1, "minimal_coaching": 2, "objective_understanding": 1, "strategy_reassessment": 9}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 7}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 2}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 9}}` |
| off_line strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 11, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 5}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 11}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 5}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R07-20261205T030239Z_r01/asteroid_capitalist | 10.029661 | 10.036861 | `{"rgb_color_analysis": 10.036861}` | 0.06355 | 0 | `{"rgb_color_analysis": 0}` |
| V889R07-20261205T030239Z_r01/blarglike | 11.296338 | 11.275388 | `{"rgb_color_analysis": 11.277068}` | 0.055383 | 0 | `{"rgb_color_analysis": 0}` |
| V889R07-20261205T030239Z_r01/cavebots | 11.202274 | 11.294941 | `{"rgb_color_analysis": 11.295063}` | 0.055507 | 0 | `{"rgb_color_analysis": 0}` |
| V889R07-20261205T030239Z_r01/off_line | 20.002939 | 20.001696 | `{"rgb_color_analysis": 19.17115}` | 0.037407 | 0 | `{"rgb_color_analysis": 244}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R07-20261205T030239Z_r01/asteroid_capitalist | 0.08 | 0.08 | 0.0 | 0.0 |
| V889R07-20261205T030239Z_r01/blarglike | 0.043333333333333335 | 0.043333333333333335 | 0.0 | 0.0 |
| V889R07-20261205T030239Z_r01/cavebots | 0.06666666666666667 | 0.06666666666666667 | 0.0 | 0.0 |
| V889R07-20261205T030239Z_r01/off_line | 0.08 | 0.08 | 0.0 | 0.0 |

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

- Total: `135.454 MiB` (142033333 bytes)
- Bytes by category: `{"other": 2346, "recording": 0, "run_metadata": 13890410, "screenshots": 43084210, "trace": 85056367}`
- Instrumentation total / mean per decision: `1.937701 s` / `0.323166 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E06 | 300.0 | 300.0 | controlled_comparison | True | 0.08117964415279556 | 0.02836805555555555 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.05940830029164888 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
