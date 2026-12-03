# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.3` / `20261203_1941`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d45f69db5a1058215aafa914885fb9e0ab1b5bb1`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 130.0 | 0.022569444444444444 | 300.0 | 25 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 16 | 0 | 0 |
| cavebots | complete | 263.0 | 0.43833333333333335 | 300.0 | 21 | 0 | 0 |
| off_line | complete | 38.0 | 0.04865556978233035 | 300.0 | 27 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.12738958689002702 | 0.12738958689002702 | 0.12738958689002702 | 0.12738958689002702 | None |
| asteroid_capitalist | raw_score | 1 | 130.0 | 130.0 | 130.0 | 130.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 263.0 | 263.0 | 263.0 | 263.0 | None |
| cavebots | normalized_score | 1 | 0.43833333333333335 | 0.43833333333333335 | 0.43833333333333335 | 0.43833333333333335 | None |
| off_line | raw_score | 1 | 38.0 | 38.0 | 38.0 | 38.0 | None |
| off_line | normalized_score | 1 | 0.04865556978233035 | 0.04865556978233035 | 0.04865556978233035 | 0.04865556978233035 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.6001}`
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
- score_resets: `[{"from": 80.0, "time_s": 110.256, "to": 0.0}, {"from": 120.0, "time_s": 188.116, "to": 0.0}, {"from": 130.0, "time_s": 264.833, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `3690`
- dispatch_rate_hz: `12.316417784907282`
- dispatched_actions: `1480`
- completed_actions: `1325`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3996, "uncertain": 298.2013}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3996`
- longest_lifecycle_without_input_s: `0.9997`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `82`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `2984`
- dispatch_rate_hz: `9.959916675817729`
- dispatched_actions: `1492`
- completed_actions: `1492`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6101}`
- lifecycle_state_percent: `{"uncertain": 100.0}`
- lifecycle_transitions: `1`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0`
- longest_lifecycle_without_input_s: `0.0`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `108`
- action_rejections: `1`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 263.0, "time_s": 272.555, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `5929`
- dispatch_rate_hz: `19.78905250523931`
- dispatched_actions: `1466`
- completed_actions: `1085`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.402, "title": 4.1998}`
- lifecycle_state_percent: `{"recovery_exhausted": 98.6, "title": 1.4}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1998`
- longest_lifecycle_without_input_s: `1.2006`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `2`
- score_resets: `[{"from": 27.0, "time_s": 162.333, "to": 3.0}, {"from": 38.0, "time_s": 276.555, "to": 1.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `4781`
- dispatch_rate_hz: `15.957848050312116`
- dispatched_actions: `936`
- completed_actions: `936`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.12738958689002702**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 5376, "mean": 0.010806, "p95": 0.027336}, "decision_latency_s": {"count": 5996, "mean": 0.010962, "p95": 0.013278}, "observation_to_action_latency_s": {"count": 4838, "mean": 0.267064, "p95": 0.321232}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.055538, "p95": 0.105471}}` |
| effective_actions | `4838` |
| effective_actions_per_s | `4.031667` |
| model_calls | `89` |
| tokens | `{"completion_tokens": 39421, "prompt_tokens": 1244483, "total_tokens": 1283904}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 10, "objective_understanding": 1, "rejection_investigation": 8}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 10}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 8}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 5, "objective_understanding": 1, "rejection_investigation": 4}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 5}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 4}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 9, "objective_understanding": 1, "rejection_investigation": 5}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 9}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 5}}` |
| off_line strategic request types | `{"entity_discovery": 3, "indicator_discovery": 5, "lifecycle_recovery": 1, "objective_understanding": 1, "rejection_investigation": 12, "strategy_reassessment": 4}` |
| off_line strategic request outcomes | `{"entity_discovery": {"completed": 3}, "indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}, "rejection_investigation": {"completed": 12}, "strategy_reassessment": {"completed": 4}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261203_1941_r01/asteroid_capitalist | 9.464954 | 9.447808 | `{"rgb_color_analysis": 9.448137}` | 0.057933 | 0 | `{"rgb_color_analysis": 0}` |
| 20261203_1941_r01/blarglike | 11.185183 | 11.156747 | `{"rgb_color_analysis": 11.1573}` | 0.056469 | 0 | `{"rgb_color_analysis": 0}` |
| 20261203_1941_r01/cavebots | 10.713021 | 10.820734 | `{"rgb_color_analysis": 10.825273}` | 0.051938 | 0 | `{"rgb_color_analysis": 0}` |
| 20261203_1941_r01/off_line | 20.003374 | 20.002772 | `{"rgb_color_analysis": 19.136109}` | 0.038947 | 0 | `{"rgb_color_analysis": 255}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261203_1941_r01/asteroid_capitalist | 0.08333333333333333 | 0.08333333333333333 | 4.996666666666667 | 4.996666666666667 |
| 20261203_1941_r01/blarglike | 0.05333333333333334 | 0.05333333333333334 | 4.996666666666667 | 4.996666666666667 |
| 20261203_1941_r01/cavebots | 0.07 | 0.07 | 4.996666666666667 | 4.996666666666667 |
| 20261203_1941_r01/off_line | 0.09 | 0.09 | 4.996666666666667 | 4.996666666666667 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `5996`; valid / invalid / expired / abstained `5996` / `2` / `0` / `3075`; errors `0`.
Latency mean / p95 / p99 `0.061066` / `0.075866` / `0.199009` seconds; recommendation age mean / p95 `0.264132` / `0.316635` seconds.
CPU agreement `120`; accepted / selected / dispatched `2904` / `1403` / `1378`; text / image / output tokens `1269279` / `629580` / `14789`.
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `187.518 MiB` (196627025 bytes)
- Bytes by category: `{"other": 2342, "recording": 0, "run_metadata": 15088133, "screenshots": 50441915, "trace": 131094635}`
- Instrumentation total / mean per decision: `3.804152 s` / `0.634448 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.3 | 300.0 | 300.0 | incomplete_reference | False | 0.0822365156850192 | 0.04515307120500782 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.04156641310997297 |

## Published raw evidence

- Publication status: `complete`; files: `10`; missing/failed: `0`.
