# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.5` / `20261203_2048`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `de1c42d5a168d62ea2a9e25d5b6fa127774f1f39`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 190.0 | 0.03298611111111111 | 300.0 | 24 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 17 | 0 | 0 |
| cavebots | complete | 92.0 | 0.15333333333333332 | 300.0 | 23 | 0 | 0 |
| off_line | complete | 53.0 | 0.0678617157490397 | 300.0 | 29 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06382275952672842 | 0.06382275952672842 | 0.06382275952672842 | 0.06382275952672842 | None |
| asteroid_capitalist | raw_score | 1 | 190.0 | 190.0 | 190.0 | 190.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.03298611111111111 | 0.03298611111111111 | 0.03298611111111111 | 0.03298611111111111 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 92.0 | 92.0 | 92.0 | 92.0 | None |
| cavebots | normalized_score | 1 | 0.15333333333333332 | 0.15333333333333332 | 0.15333333333333332 | 0.15333333333333332 | None |
| off_line | raw_score | 1 | 53.0 | 53.0 | 53.0 | 53.0 | None |
| off_line | normalized_score | 1 | 0.0678617157490397 | 0.0678617157490397 | 0.0678617157490397 | 0.0678617157490397 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 200.3846, "uncertain": 99.2155}`
- lifecycle_state_percent: `{"active": 66.88, "uncertain": 33.12}`
- lifecycle_transitions: `2`
- active_gameplay_s: `200.3846`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `8`
- action_rejections: `0`
- time_to_first_active_s: `99.4163`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 190.0, "time_s": 63.587, "to": 0.0}, {"from": 50.0, "time_s": 138.392, "to": 0.0}, {"from": 50.0, "time_s": 217.082, "to": 0.0}]`
- score_gained_per_active_second: `0.0998080690831531`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `3749`
- dispatch_rate_hz: `12.513346958161897`
- dispatched_actions: `1487`
- completed_actions: `1397`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3995000000000002, "uncertain": 298.2006}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3995000000000002`
- longest_lifecycle_without_input_s: `1.0004`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `329`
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
- dispatch_rate_hz: `9.96995661883958`
- dispatched_actions: `1493`
- completed_actions: `1492`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.61510000000004}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `22`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 92.0, "time_s": 218.747, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `5228`
- dispatch_rate_hz: `17.449053802695524`
- dispatched_actions: `1395`
- completed_actions: `987`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4021, "title": 4.2002}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2002`
- longest_lifecycle_without_input_s: `1.2005`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 28.0, "time_s": 243.477, "to": 1.0}, {"from": 12.0, "time_s": 276.542, "to": 2.0}, {"from": 53.0, "time_s": 296.579, "to": 4.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `4901`
- dispatch_rate_hz: `16.35835238915055`
- dispatched_actions: `963`
- completed_actions: `964`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06382275952672842**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5342, "mean": 0.011395, "p95": 0.026514}, "decision_latency_s": {"count": 5917, "mean": 0.011543, "p95": 0.013914}, "observation_to_action_latency_s": {"count": 4840, "mean": 0.266769, "p95": 0.315936}, "screenshot_capture_latency_s": {"count": 5917, "mean": 0.05385, "p95": 0.10141}}` |
| effective_actions | `4840` |
| effective_actions_per_s | `4.033333` |
| model_calls | `93` |
| tokens | `{"completion_tokens": 36931, "prompt_tokens": 1374415, "total_tokens": 1411346}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"entity_discovery": 2, "indicator_discovery": 6, "lifecycle_recovery": 2, "objective_understanding": 1, "rejection_investigation": 12, "strategy_reassessment": 1}` |
| asteroid_capitalist strategic request outcomes | `{"entity_discovery": {"completed": 2}, "indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 2}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 12}, "strategy_reassessment": {"completed": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 6, "objective_understanding": 1, "rejection_investigation": 5}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 6}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 5}}` |
| cavebots strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 10, "objective_understanding": 2, "rejection_investigation": 6}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 10}, "objective_understanding": {"completed": 2}, "rejection_investigation": {"completed": 6}}` |
| off_line strategic request types | `{"entity_discovery": 3, "indicator_discovery": 5, "lifecycle_recovery": 1, "objective_understanding": 1, "rejection_investigation": 12, "strategy_reassessment": 6}` |
| off_line strategic request outcomes | `{"entity_discovery": {"completed": 3}, "indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 12}, "strategy_reassessment": {"completed": 6}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261203_2048_r01/asteroid_capitalist | 9.795233 | 9.809005 | `{"rgb_color_analysis": 9.818882}` | 0.054933 | 0 | `{"rgb_color_analysis": 0}` |
| 20261203_2048_r01/blarglike | 11.175947 | 11.130776 | `{"rgb_color_analysis": 11.129623}` | 0.055945 | 0 | `{"rgb_color_analysis": 0}` |
| 20261203_2048_r01/cavebots | 11.230774 | 11.392999 | `{"rgb_color_analysis": 11.391027}` | 0.051807 | 0 | `{"rgb_color_analysis": 0}` |
| 20261203_2048_r01/off_line | 20.002277 | 19.999207 | `{"rgb_color_analysis": 19.14011}` | 0.037606 | 0 | `{"rgb_color_analysis": 254}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261203_2048_r01/asteroid_capitalist | 0.08 | 0.08 | 4.996666666666667 | 4.996666666666667 |
| 20261203_2048_r01/blarglike | 0.056666666666666664 | 0.056666666666666664 | 4.996666666666667 | 4.996666666666667 |
| 20261203_2048_r01/cavebots | 0.07666666666666666 | 0.07666666666666666 | 4.73 | 4.73 |
| 20261203_2048_r01/off_line | 0.09666666666666666 | 0.09666666666666666 | 4.996666666666667 | 4.996666666666667 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `5916`; valid / invalid / expired / abstained `5916` / `1` / `0` / `2355`; errors `0`.
Latency mean / p95 / p99 `0.060325` / `0.072652` / `0.077746` seconds; recommendation age mean / p95 `0.262297` / `0.310423` seconds.
CPU agreement `180`; accepted / selected / dispatched `3550` / `2184` / `2162`; text / image / output tokens `1270953` / `622860` / `14590`.
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `191.049 MiB` (200329136 bytes)
- Bytes by category: `{"other": 2344, "recording": 0, "run_metadata": 15142291, "screenshots": 52821488, "trace": 132363013}`
- Instrumentation total / mean per decision: `3.777862 s` / `0.638476 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.4 | 300.0 | 300.0 | controlled_comparison | True | 0.0709691545739081 | -0.007146395047179677 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.10513324047327158 |

Raw traces and machine-readable artifacts remain in the benchmark directory; the Git-tracked `abti/<run-id>/` mirror contains Markdown reports only.
