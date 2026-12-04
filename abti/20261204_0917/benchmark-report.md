# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.7` / `20261204_0917`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `95dfab3ee13e1ec7c6b16044e52cba59bfe8164d`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 230.0 | 0.03993055555555555 | 300.0 | 22 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 17 | 0 | 0 |
| cavebots | complete | 129.0 | 0.215 | 300.0 | 18 | 0 | 0 |
| off_line | complete | 82.0 | 0.10499359795134443 | 300.0 | 30 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.089981038376725 | 0.089981038376725 | 0.089981038376725 | 0.089981038376725 | None |
| asteroid_capitalist | raw_score | 1 | 230.0 | 230.0 | 230.0 | 230.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.03993055555555555 | 0.03993055555555555 | 0.03993055555555555 | 0.03993055555555555 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 129.0 | 129.0 | 129.0 | 129.0 | None |
| cavebots | normalized_score | 1 | 0.215 | 0.215 | 0.215 | 0.215 | None |
| off_line | raw_score | 1 | 82.0 | 82.0 | 82.0 | 82.0 | None |
| off_line | normalized_score | 1 | 0.10499359795134443 | 0.10499359795134443 | 0.10499359795134443 | 0.10499359795134443 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6007}`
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
- score_resets: `[{"from": 160.0, "time_s": 94.674, "to": 0.0}, {"from": 210.0, "time_s": 155.082, "to": 0.0}, {"from": 230.0, "time_s": 213.453, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `2102`
- dispatch_rate_hz: `7.016004969280779`
- dispatched_actions: `914`
- completed_actions: `775`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4001000000000001, "uncertain": 298.1999}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4001000000000001`
- longest_lifecycle_without_input_s: `0.9995999999999999`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `5`
- score_resets: `[{"from": 1.0, "time_s": 78.535, "to": 0.0}, {"from": 1.0, "time_s": 162.052, "to": 0.0}, {"from": 1.0, "time_s": 200.321, "to": 0.0}, {"from": 1.0, "time_s": 240.6, "to": 0.0}, {"from": 1.0, "time_s": 289.893, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `2982`
- dispatch_rate_hz: `9.953271028037383`
- dispatched_actions: `1491`
- completed_actions: `1491`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6021}`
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
- score_resets: `[{"from": 92.0, "time_s": 143.045, "to": 0.0}, {"from": 129.0, "time_s": 280.123, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `3491`
- dispatch_rate_hz: `11.652121263502492`
- dispatched_actions: `1117`
- completed_actions: `748`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4013, "title": 4.1997}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1997`
- longest_lifecycle_without_input_s: `1.2003`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 25.0, "time_s": 67.129, "to": 4.0}, {"from": 82.0, "time_s": 94.181, "to": 3.0}, {"from": 55.0, "time_s": 136.267, "to": 3.0}, {"from": 7.0, "time_s": 184.361, "to": 1.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `865`
- dispatch_rate_hz: `2.8871732737874707`
- dispatched_actions: `185`
- completed_actions: `188`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.089981038376725**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 3708, "mean": 0.010696, "p95": 0.023399}, "decision_latency_s": {"count": 5996, "mean": 0.006887, "p95": 0.0121}, "observation_to_action_latency_s": {"count": 3200, "mean": 0.268107, "p95": 0.308099}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.055607, "p95": 0.097383}}` |
| effective_actions | `3202` |
| effective_actions_per_s | `2.668333` |
| model_calls | `87` |
| tokens | `{"completion_tokens": 46390, "prompt_tokens": 1255276, "total_tokens": 1301666}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"mechanics_discovery": 1, "minimal_coaching": 1, "objective_understanding": 5, "strategy_reassessment": 14}` |
| asteroid_capitalist strategic request outcomes | `{"mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 5}, "strategy_reassessment": {"completed": 14}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 8}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 8}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 6, "mechanics_discovery": 1, "minimal_coaching": 1, "objective_understanding": 3, "strategy_reassessment": 6}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 3}, "strategy_reassessment": {"completed": 6}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 14, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 8}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 14}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 8}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261204_0917_r01/asteroid_capitalist | 10.016113 | 10.024937 | `{"rgb_color_analysis": 10.025094}` | 0.059603 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_0917_r01/blarglike | 11.441252 | 11.422139 | `{"rgb_color_analysis": 11.422329}` | 0.0542 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_0917_r01/cavebots | 11.692646 | 11.811124 | `{"rgb_color_analysis": 11.81095}` | 0.053365 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_0917_r01/off_line | 20.002493 | 20.001585 | `{"rgb_color_analysis": 19.177389}` | 0.037749 | 0 | `{"rgb_color_analysis": 243}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261204_0917_r01/asteroid_capitalist | 0.07333333333333333 | 0.07333333333333333 | 0.0 | 0.0 |
| 20261204_0917_r01/blarglike | 0.056666666666666664 | 0.056666666666666664 | 0.0 | 0.0 |
| 20261204_0917_r01/cavebots | 0.06 | 0.06 | 0.0 | 0.0 |
| 20261204_0917_r01/off_line | 0.1 | 0.1 | 0.0 | 0.0 |

## Tactical VLM

Server `startup_failed`; warm-up `failed`; model `Qwen/Qwen3.5-0.8B`; startup error `RuntimeError: tactical SGLang server exited during startup (2)`.
Requests `0`; valid / invalid / expired / abstained `0` / `0` / `0` / `0`; errors `0`.
Latency mean / p95 / p99 `None` / `None` / `None` seconds; recommendation age mean / p95 `None` / `None` seconds.
CPU agreement `0`; accepted / selected / dispatched `0` / `0` / `0`; text / image / output tokens `0` / `None` / `0`.
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `151.305 MiB` (158654448 bytes)
- Bytes by category: `{"other": 2350, "recording": 0, "run_metadata": 15199707, "screenshots": 47129524, "trace": 96322867}`
- Instrumentation total / mean per decision: `2.239481 s` / `0.373496 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.5 | 300.0 | 300.0 | historical_context | False | 0.06382275952672842 | 0.02615827884999658 |

Raw traces and machine-readable artifacts remain in the benchmark directory and are mirrored for this explicitly requested run under `abti/20261204_0917/`, with source checksums recorded in `evidence-manifest.json`.
