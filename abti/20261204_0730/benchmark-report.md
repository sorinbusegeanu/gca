# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.5` / `20261204_0730`
- Scope: `custom_game_subset`
- Games / duration / runs / seed / headless: `['blarglike']` / `120.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `95dfab3ee13e1ec7c6b16044e52cba59bfe8164d`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| blarglike | complete | 1.0 | 0.0 | 120.0 | 5 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |

## Visual lifecycle and action execution

### blarglike
- lifecycle_state_seconds: `{"title": 1.3984, "uncertain": 118.2007}`
- lifecycle_state_percent: `{"title": 1.17, "uncertain": 98.83}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3984`
- longest_lifecycle_without_input_s: `0.9997`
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
- physical_inputs: `1184`
- dispatch_rate_hz: `9.899740048211065`
- dispatched_actions: `592`
- completed_actions: `592`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Selected-game mean (custom subset): **0.0**; scoring coverage `{'scored': 1, 'total': 1}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 592, "mean": 0.01225, "p95": 0.024069}, "decision_latency_s": {"count": 599, "mean": 0.006802, "p95": 0.009246}, "observation_to_action_latency_s": {"count": 592, "mean": 0.268628, "p95": 0.311944}, "screenshot_capture_latency_s": {"count": 599, "mean": 0.06215, "p95": 0.105729}}` |
| effective_actions | `592` |
| effective_actions_per_s | `4.933333` |
| model_calls | `5` |
| tokens | `{"completion_tokens": 5172, "prompt_tokens": 50957, "total_tokens": 56129}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `1` |
| duration_s | `120.0` |
| blarglike strategic request types | `{"indicator_discovery": 2, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 2}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261204_0730_r01/blarglike | 11.480829 | 11.406171 | `{"rgb_color_analysis": 11.419215}` | 0.055013 | 0 | `{"rgb_color_analysis": 0}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261204_0730_r01/blarglike | 0.041666666666666664 | 0.041666666666666664 | 0.0 | 0.0 |

## Tactical VLM

Server `startup_failed`; warm-up `failed`; model `Qwen/Qwen3.5-0.8B`; startup error `RuntimeError: tactical SGLang server exited during startup (2)`.
Requests `0`; valid / invalid / expired / abstained `0` / `0` / `0` / `0`; errors `0`.
Latency mean / p95 / p99 `None` / `None` / `None` seconds; recommendation age mean / p95 `None` / `None` seconds.
CPU agreement `0`; accepted / selected / dispatched `0` / `0` / `0`; text / image / output tokens `0` / `None` / `0`.
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `41.518 MiB` (43534942 bytes)
- Bytes by category: `{"other": 587, "recording": 0, "run_metadata": 1395055, "screenshots": 32986874, "trace": 9152426}`
- Instrumentation total / mean per decision: `0.215087 s` / `0.359077 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.6.2 | 120.0 | 120.0 | historical_context | False | 0.056492 | -0.056492 |

Raw traces and machine-readable artifacts remain in the benchmark directory; the Git-tracked `abti/<run-id>/` mirror contains Markdown reports only.
