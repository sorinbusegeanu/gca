# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E02` / `V889R02-20261205T010643Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 130.0 | 0.022569444444444444 | 300.0 | 0 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 0 | 0 | 0 |
| cavebots | complete | 142.0 | 0.23666666666666666 | 300.0 | 0 | 0 | 0 |
| off_line | complete | 36.0 | 0.046094750320102434 | 300.0 | 0 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.07633271535780338 | 0.07633271535780338 | 0.07633271535780338 | 0.07633271535780338 | None |
| asteroid_capitalist | raw_score | 1 | 130.0 | 130.0 | 130.0 | 130.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | 0.022569444444444444 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 142.0 | 142.0 | 142.0 | 142.0 | None |
| cavebots | normalized_score | 1 | 0.23666666666666666 | 0.23666666666666666 | 0.23666666666666666 | 0.23666666666666666 | None |
| off_line | raw_score | 1 | 36.0 | 36.0 | 36.0 | 36.0 | None |
| off_line | normalized_score | 1 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | 0.046094750320102434 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.601}`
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
- score_resets: `[{"from": 130.0, "time_s": 88.628, "to": 0.0}, {"from": 80.0, "time_s": 228.789, "to": 0.0}, {"from": 130.0, "time_s": 291.336, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1438`
- held_input_control_s: `71.67013299999994`
- dispatch_rate_hz: `4.799716956885992`
- dispatched_actions: `647`
- completed_actions: `578`
- cancelled_actions: `657`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4011999999999998, "uncertain": 298.19899999999996}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4011999999999998`
- longest_lifecycle_without_input_s: `1.0007`
- cpu_suppressed_by_lifecycle: `1`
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
- physical_inputs: `1299`
- held_input_control_s: `36.33406700000026`
- dispatch_rate_hz: `4.335778147010583`
- dispatched_actions: `649`
- completed_actions: `648`
- cancelled_actions: `845`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.5988}`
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
- score_resets: `[{"from": 92.0, "time_s": 158.156, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1383`
- held_input_control_s: `233.7484789999999`
- dispatch_rate_hz: `4.61617336251013`
- dispatched_actions: `489`
- completed_actions: `371`
- cancelled_actions: `467`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"recovery_exhausted": 295.4002, "title": 4.1997}`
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
- score_reset_count: `0`
- score_resets: `[]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1476`
- held_input_control_s: `390.46343599999994`
- dispatch_rate_hz: `4.926570402727104`
- dispatched_actions: `300`
- completed_actions: `300`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.07633271535780338**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2272, "mean": 0.011454, "p95": 0.02404}, "decision_latency_s": {"count": 5996, "mean": 0.007099, "p95": 0.01439}, "observation_to_action_latency_s": {"count": 1897, "mean": 0.263689, "p95": 0.310835}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.055713, "p95": 0.103199}}` |
| effective_actions | `1897` |
| effective_actions_per_s | `1.580833` |
| model_calls | `0` |
| tokens | `{"completion_tokens": 0, "prompt_tokens": 0, "total_tokens": 0}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R02-20261205T010643Z_r01/asteroid_capitalist | 10.064866 | 10.062857 | `{"rgb_color_analysis": 10.062753}` | 0.059227 | 0 | `{"rgb_color_analysis": 0}` |
| V889R02-20261205T010643Z_r01/blarglike | 11.387359 | 11.377521 | `{"rgb_color_analysis": 11.382074}` | 0.05567 | 0 | `{"rgb_color_analysis": 0}` |
| V889R02-20261205T010643Z_r01/cavebots | 11.27111 | 11.432787 | `{"rgb_color_analysis": 11.433084}` | 0.05376 | 0 | `{"rgb_color_analysis": 0}` |
| V889R02-20261205T010643Z_r01/off_line | 20.001646 | 19.998398 | `{"rgb_color_analysis": 19.154179}` | 0.037533 | 0 | `{"rgb_color_analysis": 250}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R02-20261205T010643Z_r01/asteroid_capitalist | 0.0 | 0.0 | 0.0 | 0.0 |
| V889R02-20261205T010643Z_r01/blarglike | 0.0 | 0.0 | 0.0 | 0.0 |
| V889R02-20261205T010643Z_r01/cavebots | 0.0 | 0.0 | 0.0 | 0.0 |
| V889R02-20261205T010643Z_r01/off_line | 0.0 | 0.0 | 0.0 | 0.0 |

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

- Total: `133.651 MiB` (140142742 bytes)
- Bytes by category: `{"other": 2346, "recording": 0, "run_metadata": 12330330, "screenshots": 50302242, "trace": 77507824}`
- Instrumentation total / mean per decision: `1.753189 s` / `0.292393 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E01 | 300.0 | 300.0 | incomplete_reference | False | 0.029666159837814766 | 0.04666655551998861 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.09262328464219662 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
