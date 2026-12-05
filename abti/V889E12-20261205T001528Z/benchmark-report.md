# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E12` / `V889E12-20261205T001528Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | partial | 0.0 | 0.0 | 124.411 | 11 | 1 | 0 |
| blarglike | partial | 1.0 | 0.0 | 65.405 | 3 | 1 | 0 |
| cavebots | partial | 33.0 | 0.055 | 43.005 | 2 | 1 | 0 |
| off_line | partial | 52.0 | 0.06658130601792574 | 48.603 | 4 | 1 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.030395326504481436 | 0.030395326504481436 | 0.030395326504481436 | 0.030395326504481436 | None |
| asteroid_capitalist | raw_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 33.0 | 33.0 | 33.0 | 33.0 | None |
| cavebots | normalized_score | 1 | 0.055 | 0.055 | 0.055 | 0.055 | None |
| off_line | raw_score | 1 | 52.0 | 52.0 | 52.0 | 52.0 | None |
| off_line | normalized_score | 1 | 0.06658130601792574 | 0.06658130601792574 | 0.06658130601792574 | 0.06658130601792574 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 124.2002}`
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
- physical_inputs: `629`
- held_input_control_s: `45.44938600000003`
- dispatch_rate_hz: `5.064404083085213`
- dispatched_actions: `238`
- completed_actions: `220`
- cancelled_actions: `218`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 0.8015, "uncertain": 64.39869999999999}`
- lifecycle_state_percent: `{"title": 1.23, "uncertain": 98.77}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `0.8015`
- longest_lifecycle_without_input_s: `0.40080000000000005`
- cpu_suppressed_by_lifecycle: `1`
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
- physical_inputs: `283`
- held_input_control_s: `8.045735999999993`
- dispatch_rate_hz: `4.340477483197905`
- dispatched_actions: `141`
- completed_actions: `140`
- cancelled_actions: `183`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 42.8}`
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
- physical_inputs: `226`
- held_input_control_s: `37.02475699999999`
- dispatch_rate_hz: `5.280373831775702`
- dispatched_actions: `69`
- completed_actions: `54`
- cancelled_actions: `64`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 44.2008, "title": 4.1993}`
- lifecycle_state_percent: `{"recovery_exhausted": 91.32, "title": 8.68}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `4.1993`
- longest_lifecycle_without_input_s: `1.2003`
- cpu_suppressed_by_lifecycle: `3`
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
- physical_inputs: `234`
- held_input_control_s: `59.68915099999998`
- dispatch_rate_hz: `4.834700754750506`
- dispatched_actions: `48`
- completed_actions: `48`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.030395326504481436**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 528, "mean": 0.014427, "p95": 0.029629}, "decision_latency_s": {"count": 1403, "mean": 0.008609, "p95": 0.016682}, "observation_to_action_latency_s": {"count": 462, "mean": 0.271397, "p95": 0.32053}, "screenshot_capture_latency_s": {"count": 1407, "mean": 0.061886, "p95": 0.110358}}` |
| effective_actions | `462` |
| effective_actions_per_s | `1.641651` |
| model_calls | `20` |
| tokens | `{"completion_tokens": 10770, "prompt_tokens": 284229, "total_tokens": 294999}` |
| execution_errors | `4` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `281.424` |
| asteroid_capitalist strategic request types | `{"indicator_discovery": 4, "minimal_coaching": 1, "objective_understanding": 1, "strategy_reassessment": 5}` |
| asteroid_capitalist strategic request outcomes | `{"indicator_discovery": {"completed": 4}, "minimal_coaching": {"completed": 1}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 5}}` |
| blarglike strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 1, "objective_understanding": 1}` |
| blarglike strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| cavebots strategic request types | `{"indicator_discovery": 1, "objective_understanding": 1}` |
| cavebots strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "objective_understanding": {"completed": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 2, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 2}, "objective_understanding": {"completed": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889E12-20261205T001528Z_r01/asteroid_capitalist | 9.431514 | 9.43046 | `{"rgb_color_analysis": 9.449383}` | 0.061655 | 0 | `{"rgb_color_analysis": 0}` |
| V889E12-20261205T001528Z_r01/blarglike | 11.122026 | 11.008763 | `{"rgb_color_analysis": 11.002406}` | 0.056015 | 0 | `{"rgb_color_analysis": 0}` |
| V889E12-20261205T001528Z_r01/cavebots | 10.646244 | 11.563961 | `{"rgb_color_analysis": 11.616867}` | 0.052549 | 0 | `{"rgb_color_analysis": 0}` |
| V889E12-20261205T001528Z_r01/off_line | 20.020016 | 20.011328 | `{"rgb_color_analysis": 19.172216}` | 0.04989 | 0 | `{"rgb_color_analysis": 36}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889E12-20261205T001528Z_r01/asteroid_capitalist | 0.08841672592058004 | 0.08841672592058004 | 4.991526072425473 | 4.991526072425473 |
| V889E12-20261205T001528Z_r01/blarglike | 0.04586795694416167 | 0.04586795694416167 | 4.984317987932235 | 4.984317987932235 |
| V889E12-20261205T001528Z_r01/cavebots | 0.04650591407141081 | 0.04650591407141081 | 4.976132805640956 | 4.976132805640956 |
| V889E12-20261205T001528Z_r01/off_line | 0.08229884352786415 | 0.08229884352786415 | 4.979080033435781 | 4.979080033435781 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `1403`; valid / invalid / expired / abstained `1403` / `3` / `0` / `867`; errors `0`.
Latency mean / p95 / p99 `0.061166` / `0.072932` / `0.075298` seconds; recommendation age mean / p95 `0.265938` / `0.31491` seconds.
CPU agreement `45`; accepted / selected / dispatched `535` / `139` / `123`; text / image / output tokens `307671` / `143736` / `3332`.
Proposal kinds `{"abstain": 181, "candidate": 75}`; CPU decisions changed by tactical input `103` / `534` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{"no_useful_intervention": 867}`; visual views `{"overview": 1403}`; validated visual findings `0`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s 0.204946 / 0.218321 / 0.226333; capture_to_arbitration_s 0.265938 / 0.31491 / 0.334107; capture_to_completion_s 0.131785 / 0.190005 / 0.20814; inference_s 0.046534 / 0.05653 / 0.058587; preprocessing_s 0.014479 / 0.018721 / 0.020403; queue_wait_s 0.001985 / 0.004293 / 0.005375
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `84.579 MiB` (88687870 bytes)
- Bytes by category: `{"other": 2344, "recording": 0, "run_metadata": 4789514, "screenshots": 51950207, "trace": 31945805}`
- Instrumentation total / mean per decision: `0.888741 s` / `0.633457 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E11 | 300.0 | 300.0 | incomplete_reference | False | 0.031665446964486275 | -0.0012701204600048394 |
| V8.1b | 300.0 | 300.0 | incomplete_current_run | False | 0.168956 | -0.13856067349551857 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
