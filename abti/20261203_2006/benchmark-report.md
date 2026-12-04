# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.4` / `20261203_2006`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `de1c42d5a168d62ea2a9e25d5b6fa127774f1f39`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 140.0 | 0.024305555555555556 | 300.0 | 25 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 18 | 0 | 0 |
| cavebots | complete | 135.0 | 0.225 | 300.0 | 23 | 0 | 0 |
| off_line | complete | 27.0 | 0.034571062740076826 | 300.0 | 29 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0709691545739081 | 0.0709691545739081 | 0.0709691545739081 | 0.0709691545739081 | None |
| asteroid_capitalist | raw_score | 1 | 140.0 | 140.0 | 140.0 | 140.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.024305555555555556 | 0.024305555555555556 | 0.024305555555555556 | 0.024305555555555556 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 135.0 | 135.0 | 135.0 | 135.0 | None |
| cavebots | normalized_score | 1 | 0.225 | 0.225 | 0.225 | 0.225 | None |
| off_line | raw_score | 1 | 27.0 | 27.0 | 27.0 | 27.0 | None |
| off_line | normalized_score | 1 | 0.034571062740076826 | 0.034571062740076826 | 0.034571062740076826 | 0.034571062740076826 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.5997}`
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
- score_resets: `[{"from": 10.0, "time_s": 80.682, "to": 0.0}, {"from": 140.0, "time_s": 145.281, "to": 0.0}, {"from": 50.0, "time_s": 280.656, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `3782`
- dispatch_rate_hz: `12.623510637694231`
- dispatched_actions: `1489`
- completed_actions: `1416`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3996000000000002, "uncertain": 298.20050000000003}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3996000000000002`
- longest_lifecycle_without_input_s: `0.9983000000000001`
- cpu_suppressed_by_lifecycle: `0`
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
- physical_inputs: `2987`
- dispatch_rate_hz: `9.969956618839579`
- dispatched_actions: `1493`
- completed_actions: `1492`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6059}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `4`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 135.0, "time_s": 211.656, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `5403`
- dispatch_rate_hz: `18.033690257768622`
- dispatched_actions: `1425`
- completed_actions: `1040`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.3995, "title": 4.199999999999999}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.199999999999999`
- longest_lifecycle_without_input_s: `1.1999`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 27.0, "time_s": 186.378, "to": 1.0}, {"from": 6.0, "time_s": 295.595, "to": 2.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `4461`
- dispatch_rate_hz: `14.889877987112797`
- dispatched_actions: `885`
- completed_actions: `886`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.0709691545739081**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5293, "mean": 0.009903, "p95": 0.026398}, "decision_latency_s": {"count": 5952, "mean": 0.008927, "p95": 0.011777}, "observation_to_action_latency_s": {"count": 4833, "mean": 0.265413, "p95": 0.315601}, "screenshot_capture_latency_s": {"count": 5952, "mean": 0.054523, "p95": 0.103392}}` |
| effective_actions | `4834` |
| effective_actions_per_s | `4.028333` |
| model_calls | `95` |
| tokens | `{"completion_tokens": 37483, "prompt_tokens": 1325213, "total_tokens": 1362696}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 11, "objective_understanding": 2, "rejection_investigation": 7}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 11}, "objective_understanding": {"completed": 2}, "rejection_investigation": {"completed": 7}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 7, "objective_understanding": 1, "rejection_investigation": 5}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 7}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 5}}` |
| cavebots strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 11, "objective_understanding": 1, "rejection_investigation": 5}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 11}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 5}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"entity_discovery": 3, "indicator_discovery": 5, "lifecycle_recovery": 1, "objective_understanding": 1, "rejection_investigation": 12, "strategy_reassessment": 6}` |
| off_line strategic request outcomes | `{"entity_discovery": {"completed": 3}, "indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 12}, "strategy_reassessment": {"completed": 6}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261203_2006_r01/asteroid_capitalist | 9.816316 | 9.819787 | `{"rgb_color_analysis": 9.826145}` | 0.055302 | 0 | `{"rgb_color_analysis": 0}` |
| 20261203_2006_r01/blarglike | 11.15358 | 11.128815 | `{"rgb_color_analysis": 11.1306}` | 0.055786 | 0 | `{"rgb_color_analysis": 0}` |
| 20261203_2006_r01/cavebots | 11.077068 | 11.241547 | `{"rgb_color_analysis": 11.24063}` | 0.052348 | 0 | `{"rgb_color_analysis": 0}` |
| 20261203_2006_r01/off_line | 20.002312 | 20.002649 | `{"rgb_color_analysis": 19.143293}` | 0.038494 | 0 | `{"rgb_color_analysis": 252}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261203_2006_r01/asteroid_capitalist | 0.08333333333333333 | 0.08333333333333333 | 4.996666666666667 | 4.996666666666667 |
| 20261203_2006_r01/blarglike | 0.06 | 0.06 | 4.996666666666667 | 4.996666666666667 |
| 20261203_2006_r01/cavebots | 0.07666666666666666 | 0.07666666666666666 | 4.85 | 4.85 |
| 20261203_2006_r01/off_line | 0.09666666666666666 | 0.09666666666666666 | 4.996666666666667 | 4.996666666666667 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `5952`; valid / invalid / expired / abstained `5952` / `1` / `0` / `2417`; errors `0`.
Latency mean / p95 / p99 `0.0574` / `0.072038` / `0.075286` seconds; recommendation age mean / p95 `0.259996` / `0.309265` seconds.
CPU agreement `120`; accepted / selected / dispatched `3528` / `1884` / `1867`; text / image / output tokens `1280355` / `625884` / `15177`.
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `187.027 MiB` (196112363 bytes)
- Bytes by category: `{"other": 2349, "recording": 0, "run_metadata": 14709623, "screenshots": 50745355, "trace": 130655036}`
- Instrumentation total / mean per decision: `3.769234 s` / `0.633272 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.5 | 300.0 | 300.0 | controlled_comparison | True | 0.06382275952672842 | 0.007146395047179677 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.0979868454260919 |

Raw traces and machine-readable artifacts remain in the benchmark directory; the Git-tracked `abti/<run-id>/` mirror contains Markdown reports only.
