# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.6` / `20261204_0754`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `95dfab3ee13e1ec7c6b16044e52cba59bfe8164d`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 180.0 | 0.03125 | 300.0 | 27 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 16 | 0 | 0 |
| cavebots | complete | 120.0 | 0.2 | 300.0 | 24 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 30 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06581506081946223 | 0.06581506081946223 | 0.06581506081946223 | 0.06581506081946223 | None |
| asteroid_capitalist | raw_score | 1 | 180.0 | 180.0 | 180.0 | 180.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.03125 | 0.03125 | 0.03125 | 0.03125 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 120.0 | 120.0 | 120.0 | 120.0 | None |
| cavebots | normalized_score | 1 | 0.2 | 0.2 | 0.2 | 0.2 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.59959999999995}`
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
- score_reset_count: `4`
- score_resets: `[{"from": 150.0, "time_s": 57.454, "to": 0.0}, {"from": 180.0, "time_s": 117.796, "to": 0.0}, {"from": 30.0, "time_s": 181.273, "to": 0.0}, {"from": 90.0, "time_s": 244.722, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `2227`
- dispatch_rate_hz: `7.4332542500056755`
- dispatched_actions: `911`
- completed_actions: `809`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 0.7995, "uncertain": 298.8003}`
- lifecycle_state_percent: `{"title": 0.27, "uncertain": 99.73}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0.7995`
- longest_lifecycle_without_input_s: `0.39979999999999993`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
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
- physical_inputs: `2993`
- dispatch_rate_hz: `9.989993317752548`
- dispatched_actions: `1496`
- completed_actions: `1495`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6001}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `203`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `2878`
- dispatch_rate_hz: `9.606138315708172`
- dispatched_actions: `937`
- completed_actions: `666`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.3992, "title": 4.2002999999999995}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.2002999999999995`
- longest_lifecycle_without_input_s: `1.2006`
- cpu_suppressed_by_lifecycle: `0`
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
- physical_inputs: `684`
- dispatch_rate_hz: `2.283047868904988`
- dispatched_actions: `152`
- completed_actions: `152`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06581506081946223**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 3496, "mean": 0.011365, "p95": 0.024069}, "decision_latency_s": {"count": 5996, "mean": 0.007122, "p95": 0.012631}, "observation_to_action_latency_s": {"count": 3122, "mean": 0.270002, "p95": 0.317959}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.056303, "p95": 0.101958}}` |
| effective_actions | `3122` |
| effective_actions_per_s | `2.601667` |
| model_calls | `97` |
| tokens | `{"completion_tokens": 32910, "prompt_tokens": 1202994, "total_tokens": 1235904}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 3, "lifecycle_recovery": 12, "objective_understanding": 1, "rejection_investigation": 10}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 3}, "lifecycle_recovery": {"completed": 12}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 10}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 6, "objective_understanding": 1, "rejection_investigation": 4}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 6}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 4}}` |
| cavebots strategic request types | `{"indicator_discovery": 3, "lifecycle_recovery": 10, "objective_understanding": 2, "rejection_investigation": 9}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 3}, "lifecycle_recovery": {"completed": 10}, "objective_understanding": {"completed": 2}, "rejection_investigation": {"completed": 9}}` |
| off_line strategic request types | `{"entity_discovery": 1, "indicator_discovery": 3, "lifecycle_recovery": 15, "objective_understanding": 1, "rejection_investigation": 9}` |
| off_line strategic request outcomes | `{"entity_discovery": {"completed": 1}, "indicator_discovery": {"completed": 3}, "lifecycle_recovery": {"completed": 15}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 9}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261204_0754_r01/asteroid_capitalist | 10.016986 | 10.021881 | `{"rgb_color_analysis": 10.021925}` | 0.068701 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_0754_r01/blarglike | 11.479332 | 11.451153 | `{"rgb_color_analysis": 11.45096}` | 0.05474 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_0754_r01/cavebots | 12.297321 | 12.376941 | `{"rgb_color_analysis": 12.376813}` | 0.048289 | 0 | `{"rgb_color_analysis": 0}` |
| 20261204_0754_r01/off_line | 20.002762 | 20.001612 | `{"rgb_color_analysis": 19.169223}` | 0.037173 | 0 | `{"rgb_color_analysis": 245}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261204_0754_r01/asteroid_capitalist | 0.09 | 0.09 | 0.0 | 0.0 |
| 20261204_0754_r01/blarglike | 0.05333333333333334 | 0.05333333333333334 | 0.0 | 0.0 |
| 20261204_0754_r01/cavebots | 0.08 | 0.08 | 0.0 | 0.0 |
| 20261204_0754_r01/off_line | 0.1 | 0.1 | 0.0 | 0.0 |

## Tactical VLM

Server `startup_failed`; warm-up `failed`; model `Qwen/Qwen3.5-0.8B`; startup error `RuntimeError: tactical SGLang server exited during startup (2)`.
Requests `0`; valid / invalid / expired / abstained `0` / `0` / `0` / `0`; errors `0`.
Latency mean / p95 / p99 `None` / `None` / `None` seconds; recommendation age mean / p95 `None` / `None` seconds.
CPU agreement `0`; accepted / selected / dispatched `0` / `0` / `0`; text / image / output tokens `0` / `None` / `0`.
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `143.107 MiB` (150059002 bytes)
- Bytes by category: `{"other": 2352, "recording": 0, "run_metadata": 13896708, "screenshots": 42356807, "trace": 93803135}`
- Instrumentation total / mean per decision: `2.238345 s` / `0.373306 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.5 | 300.0 | 300.0 | historical_context | False | 0.06382275952672842 | 0.0019923012927338113 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.10314093918053777 |

Raw traces and machine-readable artifacts are also published in `abti/20261204_0754/`, with checksums in `evidence-manifest.json`. Tactical inference was unavailable in this run: SGLang startup failed in `/usr/bin/python3.12`, so the benchmark used CPU and strategic Luna fallback. This makes the V8.8.5 score comparison capability-mismatched even though duration, games, seed and artifact profile match.

## V8.8.5 score comparison

| Game | V8.8.5 normalized | V8.8.6 normalized | Delta |
|---|---:|---:|---:|
| Asteroid Capitalist | 0.032986 | 0.031250 | -0.001736 |
| Blarglike | 0.001110 | 0.000000 | -0.001110 |
| Cavebots | 0.153333 | 0.200000 | +0.046667 |
| Off Line | 0.067862 | 0.032010 | -0.035851 |
| Aggregate | 0.063823 | 0.065815 | +0.001992 (+3.12%) |

This one-run score difference is descriptive only. V8.8.5 had 5,916 successful tactical requests and 2,162 dispatches; V8.8.6 had zero tactical requests/dispatches and 5,996 skipped requests. Do not infer that the CPU learning changes caused the aggregate increase.

The run recorded 6,226 aggregate action-effect samples (6,230 embedded records), 4,192 unchanged effects, 907 repeated-ineffective effects and 1,157 learned-penalty selection changes. No objective reward events or confirmed entity/action causal relationships were recorded. Seven distinct indicators have registration events in Asteroid Capitalist, Cavebots and Off Line. Blarglike has 25 accepted proposals but no registration event. A single Cavebots defeat cue had no eligible dispatches and remained unattributed. Three games never confirmed active gameplay; Off Line was recovery-exhausted for 98.6% of its duration.
