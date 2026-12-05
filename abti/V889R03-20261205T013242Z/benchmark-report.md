# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E03` / `V889R03-20261205T013242Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 100.0 | 0.017361111111111112 | 300.0 | 29 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 29 | 0 | 0 |
| cavebots | complete | 111.0 | 0.185 | 300.0 | 29 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.058870308075597386 | 0.058870308075597386 | 0.058870308075597386 | 0.058870308075597386 | None |
| asteroid_capitalist | raw_score | 1 | 100.0 | 100.0 | 100.0 | 100.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.017361111111111112 | 0.017361111111111112 | 0.017361111111111112 | 0.017361111111111112 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 111.0 | 111.0 | 111.0 | 111.0 | None |
| cavebots | normalized_score | 1 | 0.185 | 0.185 | 0.185 | 0.185 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.59909999999996}`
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
- score_resets: `[{"from": 60.0, "time_s": 271.549, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1508`
- held_input_control_s: `102.6130689999996`
- dispatch_rate_hz: `5.03339295745548`
- dispatched_actions: `601`
- completed_actions: `549`
- cancelled_actions: `565`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4013000000000002, "uncertain": 298.1986}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4013000000000002`
- longest_lifecycle_without_input_s: `1.0014`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `6`
- score_resets: `[{"from": 2.0, "time_s": 54.486, "to": 0.0}, {"from": 1.0, "time_s": 93.854, "to": 0.0}, {"from": 1.0, "time_s": 132.111, "to": 0.0}, {"from": 1.0, "time_s": 183.475, "to": 0.0}, {"from": 1.0, "time_s": 218.743, "to": 0.0}, {"from": 1.0, "time_s": 253.01, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1381`
- held_input_control_s: `38.72999800000013`
- dispatch_rate_hz: `4.609480844285996`
- dispatched_actions: `690`
- completed_actions: `689`
- cancelled_actions: `806`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.61120000000005}`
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
- score_resets: `[{"from": 105.0, "time_s": 142.277, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1265`
- held_input_control_s: `197.60610200000025`
- dispatch_rate_hz: `4.222138558238142`
- dispatched_actions: `494`
- completed_actions: `379`
- cancelled_actions: `492`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4012, "title": 4.1997}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1997`
- longest_lifecycle_without_input_s: `1.2001`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `6`
- score_resets: `[{"from": 25.0, "time_s": 32.064, "to": 1.0}, {"from": 20.0, "time_s": 83.157, "to": 0.0}, {"from": 18.0, "time_s": 144.279, "to": 0.0}, {"from": 12.0, "time_s": 205.396, "to": 3.0}, {"from": 18.0, "time_s": 225.435, "to": 1.0}, {"from": 3.0, "time_s": 266.516, "to": 1.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1362`
- held_input_control_s: `360.167722`
- dispatch_rate_hz: `4.546047758868548`
- dispatched_actions: `310`
- completed_actions: `311`
- cancelled_actions: `2`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.058870308075597386**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2260, "mean": 0.012166, "p95": 0.026575}, "decision_latency_s": {"count": 5995, "mean": 0.008219, "p95": 0.018567}, "observation_to_action_latency_s": {"count": 1926, "mean": 0.262483, "p95": 0.311549}, "screenshot_capture_latency_s": {"count": 5995, "mean": 0.052934, "p95": 0.103184}}` |
| effective_actions | `1928` |
| effective_actions_per_s | `1.606667` |
| model_calls | `118` |
| tokens | `{"completion_tokens": 36705, "prompt_tokens": 1871863, "total_tokens": 1908568}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "strategy_reassessment": 25}` |
| asteroid_capitalist strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 25}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 1, "strategy_reassessment": 25}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 25}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"lifecycle_recovery": 2, "minimal_coaching": 2, "rejection_investigation": 1, "strategy_reassessment": 24}` |
| cavebots strategic request outcomes | `{"lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 2}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 24}}` |
| off_line strategic request types | `{"lifecycle_recovery": 16, "minimal_coaching": 1, "strategy_reassessment": 13}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 16}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 13}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R03-20261205T013242Z_r01/asteroid_capitalist | 9.839079 | 9.830774 | `{"rgb_color_analysis": 9.830673}` | 0.057027 | 0 | `{"rgb_color_analysis": 0}` |
| V889R03-20261205T013242Z_r01/blarglike | 11.362726 | 11.337642 | `{"rgb_color_analysis": 11.339582}` | 0.055845 | 0 | `{"rgb_color_analysis": 0}` |
| V889R03-20261205T013242Z_r01/cavebots | 11.429273 | 11.519858 | `{"rgb_color_analysis": 11.520054}` | 0.052893 | 0 | `{"rgb_color_analysis": 0}` |
| V889R03-20261205T013242Z_r01/off_line | 20.002461 | 20.002741 | `{"rgb_color_analysis": 19.170799}` | 0.027528 | 0 | `{"rgb_color_analysis": 245}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R03-20261205T013242Z_r01/asteroid_capitalist | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889R03-20261205T013242Z_r01/blarglike | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889R03-20261205T013242Z_r01/cavebots | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889R03-20261205T013242Z_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 0.0 | 0.0 |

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

- Total: `136.732 MiB` (143373378 bytes)
- Bytes by category: `{"other": 2352, "recording": 0, "run_metadata": 14364618, "screenshots": 43071311, "trace": 85935097}`
- Instrumentation total / mean per decision: `1.954963 s` / `0.326099 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E02 | 300.0 | 300.0 | historical_context | False | 0.07633271535780338 | -0.017462407282205994 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.11008569192440261 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
