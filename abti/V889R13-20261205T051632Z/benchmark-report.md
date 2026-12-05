# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E13` / `V889R13-20261205T051632Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 180.0 | 0.03125 | 300.0 | 25 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 16 | 0 | 0 |
| cavebots | complete | 117.0 | 0.195 | 300.0 | 23 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06456506081946223 | 0.06456506081946223 | 0.06456506081946223 | 0.06456506081946223 | None |
| asteroid_capitalist | raw_score | 1 | 180.0 | 180.0 | 180.0 | 180.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.03125 | 0.03125 | 0.03125 | 0.03125 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 117.0 | 117.0 | 117.0 | 117.0 | None |
| cavebots | normalized_score | 1 | 0.195 | 0.195 | 0.195 | 0.195 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.5999}`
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
- score_resets: `[{"from": 180.0, "time_s": 106.067, "to": 0.0}, {"from": 80.0, "time_s": 185.729, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1588`
- held_input_control_s: `45.17312699999997`
- dispatch_rate_hz: `5.300402303205042`
- dispatched_actions: `672`
- completed_actions: `605`
- cancelled_actions: `706`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4005, "uncertain": 298.2002}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4005`
- longest_lifecycle_without_input_s: `1.0003`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 1.0, "time_s": 85.615, "to": 0.0}, {"from": 1.0, "time_s": 123.828, "to": 0.0}, {"from": 1.0, "time_s": 209.494, "to": 0.0}, {"from": 1.0, "time_s": 251.777, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1287`
- held_input_control_s: `36.639781000000895`
- dispatch_rate_hz: `4.2957176001257675`
- dispatched_actions: `643`
- completed_actions: `642`
- cancelled_actions: `851`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6176}`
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
- physical_inputs: `1154`
- held_input_control_s: `49.63120300000035`
- dispatch_rate_hz: `3.8515761423894994`
- dispatched_actions: `593`
- completed_actions: `450`
- cancelled_actions: `930`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 43.19980000000004, "recovery_exhausted": 252.20049999999998, "title": 4.2002999999999995}`
- lifecycle_state_percent: `{"active": 14.42, "recovery_exhausted": 84.18, "title": 1.4}`
- lifecycle_transitions: `3`
- active_gameplay_s: `43.19980000000004`
- lifecycle_owned_s: `4.2002999999999995`
- longest_lifecycle_without_input_s: `1.2005000000000001`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [253.3525124132866], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 1}`
- recognized_signatures: `2`
- action_rejections: `0`
- time_to_first_active_s: `256.6011`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `4`
- score_resets: `[{"from": 25.0, "time_s": 65.13, "to": 4.0}, {"from": 6.0, "time_s": 92.186, "to": 1.0}, {"from": 24.0, "time_s": 216.434, "to": 1.0}, {"from": 12.0, "time_s": 274.55, "to": 0.0}]`
- score_gained_per_active_second: `0.5555581275839235`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1349`
- held_input_control_s: `392.8978470000002`
- dispatch_rate_hz: `4.502661209623745`
- dispatched_actions: `287`
- completed_actions: `287`
- cancelled_actions: `4`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06456506081946223**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2405, "mean": 0.013213, "p95": 0.028568}, "decision_latency_s": {"count": 5996, "mean": 0.008755, "p95": 0.018515}, "observation_to_action_latency_s": {"count": 1984, "mean": 0.267186, "p95": 0.316234}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.057696, "p95": 0.106411}}` |
| effective_actions | `1984` |
| effective_actions_per_s | `1.653333` |
| model_calls | `95` |
| tokens | `{"completion_tokens": 40722, "prompt_tokens": 1397291, "total_tokens": 1438013}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 5, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 18}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 18}}` |
| blarglike strategic request types | `{"indicator_discovery": 5, "lifecycle_recovery": 1, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 7}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 7}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 9, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 11}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 9}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 11}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 6, "lifecycle_recovery": 14, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 8}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 6}, "lifecycle_recovery": {"completed": 14}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 8}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R13-20261205T051632Z_r01/asteroid_capitalist | 9.817124 | 9.817254 | `{"rgb_color_analysis": 9.823274}` | 0.065226 | 0 | `{"rgb_color_analysis": 0}` |
| V889R13-20261205T051632Z_r01/blarglike | 11.198669 | 11.190526 | `{"rgb_color_analysis": 11.193221}` | 0.055889 | 0 | `{"rgb_color_analysis": 0}` |
| V889R13-20261205T051632Z_r01/cavebots | 12.06153 | 12.147245 | `{"rgb_color_analysis": 12.147516}` | 0.050613 | 0 | `{"rgb_color_analysis": 0}` |
| V889R13-20261205T051632Z_r01/off_line | 20.002148 | 19.99872 | `{"rgb_color_analysis": 19.144701}` | 0.038518 | 0 | `{"rgb_color_analysis": 253}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R13-20261205T051632Z_r01/asteroid_capitalist | 0.08333333333333333 | 0.08333333333333333 | 2.5 | 2.5 |
| V889R13-20261205T051632Z_r01/blarglike | 0.05333333333333334 | 0.05333333333333334 | 2.4966666666666666 | 2.4966666666666666 |
| V889R13-20261205T051632Z_r01/cavebots | 0.07666666666666666 | 0.07666666666666666 | 2.4966666666666666 | 2.4966666666666666 |
| V889R13-20261205T051632Z_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 2.5 | 2.5 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `failed`; model `Qwen/Qwen3.5-0.8B`; startup error `ValueError: tactical response must be a JSON object`.
Requests `2998`; valid / invalid / expired / abstained `0` / `2998` / `0` / `0`; errors `2998`.
Latency mean / p95 / p99 `None` / `None` / `None` seconds; recommendation age mean / p95 `None` / `None` seconds.
CPU agreement `0`; accepted / selected / dispatched `0` / `0` / `0`; text / image / output tokens `0` / `None` / `0`.
Proposal kinds `{}`; CPU decisions changed by tactical input `0` / `0` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{"overview": 2998}`; validated visual findings `0`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s None / None / None; capture_to_arbitration_s None / None / None; capture_to_completion_s None / None / None; inference_s None / None / None; preprocessing_s 0.012122 / 0.018251 / 0.020098; queue_wait_s None / None / None
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `173.904 MiB` (182352045 bytes)
- Bytes by category: `{"other": 2352, "recording": 0, "run_metadata": 16289021, "screenshots": 44926660, "trace": 121134012}`
- Instrumentation total / mean per decision: `2.995318 s` / `0.499553 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E12 | 300.0 | 300.0 | historical_context | False | 0.07538196958505819 | -0.010816908765595962 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.10439093918053777 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
