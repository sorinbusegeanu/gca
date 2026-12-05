# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9-E04` / `V889R04-20261205T015356Z`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `d7225e15e266be6a7be01792620bcaf34047ebd9`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 140.0 | 0.024305555555555556 | 300.0 | 28 | 0 | 0 |
| blarglike | complete | 1.0 | 0.0 | 300.0 | 29 | 0 | 0 |
| cavebots | complete | 130.0 | 0.21666666666666667 | 300.0 | 28 | 0 | 0 |
| off_line | complete | 25.0 | 0.03201024327784891 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06824561637501779 | 0.06824561637501779 | 0.06824561637501779 | 0.06824561637501779 | None |
| asteroid_capitalist | raw_score | 1 | 140.0 | 140.0 | 140.0 | 140.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.024305555555555556 | 0.024305555555555556 | 0.024305555555555556 | 0.024305555555555556 | None |
| blarglike | raw_score | 1 | 1.0 | 1.0 | 1.0 | 1.0 | None |
| blarglike | normalized_score | 1 | 0.0 | 0.0 | 0.0 | 0.0 | None |
| cavebots | raw_score | 1 | 130.0 | 130.0 | 130.0 | 130.0 | None |
| cavebots | normalized_score | 1 | 0.21666666666666667 | 0.21666666666666667 | 0.21666666666666667 | 0.21666666666666667 | None |
| off_line | raw_score | 1 | 25.0 | 25.0 | 25.0 | 25.0 | None |
| off_line | normalized_score | 1 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | 0.03201024327784891 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"uncertain": 299.5982}`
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
- score_resets: `[{"from": 80.0, "time_s": 93.699, "to": 0.0}, {"from": 140.0, "time_s": 197.458, "to": 0.0}, {"from": 70.0, "time_s": 292.246, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1490`
- held_input_control_s: `147.3301849999999`
- dispatch_rate_hz: `4.973327610112477`
- dispatched_actions: `563`
- completed_actions: `519`
- cancelled_actions: `496`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.3999000000000001, "uncertain": 298.20090000000005}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.3999000000000001`
- longest_lifecycle_without_input_s: `0.9994000000000001`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `7`
- score_resets: `[{"from": 1.0, "time_s": 57.452, "to": 0.0}, {"from": 1.0, "time_s": 100.766, "to": 0.0}, {"from": 1.0, "time_s": 141.054, "to": 0.0}, {"from": 1.0, "time_s": 186.374, "to": 0.0}, {"from": 1.0, "time_s": 219.634, "to": 0.0}, {"from": 1.0, "time_s": 262.957, "to": 0.0}, {"from": 1.0, "time_s": 294.222, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1369`
- held_input_control_s: `38.59879900000027`
- dispatch_rate_hz: `4.569413699829906`
- dispatched_actions: `684`
- completed_actions: `683`
- cancelled_actions: `810`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"uncertain": 299.6002}`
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
- score_resets: `[{"from": 89.0, "time_s": 146.247, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1414`
- held_input_control_s: `191.32109400000036`
- dispatch_rate_hz: `4.719623017608133`
- dispatched_actions: `527`
- completed_actions: `409`
- cancelled_actions: `509`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 145.39990000000003, "recovery_exhausted": 150.0009, "title": 4.199299999999999}`
- lifecycle_state_percent: `{"active": 48.53, "recovery_exhausted": 50.07, "title": 1.4}`
- lifecycle_transitions: `3`
- active_gameplay_s: `145.39990000000003`
- lifecycle_owned_s: `4.199299999999999`
- longest_lifecycle_without_input_s: `1.2005`
- cpu_suppressed_by_lifecycle: `3`
- recovery: `{"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_latency_s": [151.15629656036617], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 1}`
- recognized_signatures: `28`
- action_rejections: `0`
- time_to_first_active_s: `154.4012`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `12`
- score_resets: `[{"from": 25.0, "time_s": 20.043, "to": 3.0}, {"from": 18.0, "time_s": 52.107, "to": 1.0}, {"from": 6.0, "time_s": 93.185, "to": 0.0}, {"from": 8.0, "time_s": 136.273, "to": 5.0}, {"from": 6.0, "time_s": 154.309, "to": 0.0}, {"from": 18.0, "time_s": 174.346, "to": 2.0}, {"from": 5.0, "time_s": 194.381, "to": 2.0}, {"from": 12.0, "time_s": 223.44, "to": 3.0}, {"from": 6.0, "time_s": 233.458, "to": 1.0}, {"from": 5.0, "time_s": 244.479, "to": 1.0}, {"from": 5.0, "time_s": 253.497, "to": 1.0}, {"from": 4.0, "time_s": 266.522, "to": 1.0}]`
- score_gained_per_active_second: `0.04126550293363337`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1461`
- held_input_control_s: `366.8461010000001`
- dispatch_rate_hz: `4.876500374999874`
- dispatched_actions: `318`
- completed_actions: `330`
- cancelled_actions: `9`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06824561637501779**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2253, "mean": 0.012087, "p95": 0.026095}, "decision_latency_s": {"count": 5996, "mean": 0.007791, "p95": 0.017413}, "observation_to_action_latency_s": {"count": 1930, "mean": 0.264276, "p95": 0.312699}, "screenshot_capture_latency_s": {"count": 5996, "mean": 0.05579, "p95": 0.103825}}` |
| effective_actions | `1941` |
| effective_actions_per_s | `1.6175` |
| model_calls | `116` |
| tokens | `{"completion_tokens": 36924, "prompt_tokens": 1849621, "total_tokens": 1886545}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"lifecycle_recovery": 3, "minimal_coaching": 3, "rejection_investigation": 1, "strategy_reassessment": 20}` |
| asteroid_capitalist strategic request outcomes | `{"lifecycle_recovery": {"completed": 3}, "minimal_coaching": {"completed": 3}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 20}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"lifecycle_recovery": 3, "minimal_coaching": 2, "rejection_investigation": 1, "strategy_reassessment": 22}` |
| blarglike strategic request outcomes | `{"lifecycle_recovery": {"completed": 3}, "minimal_coaching": {"completed": 2}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 22}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"lifecycle_recovery": 1, "minimal_coaching": 1, "rejection_investigation": 1, "strategy_reassessment": 24}` |
| cavebots strategic request outcomes | `{"lifecycle_recovery": {"completed": 1}, "minimal_coaching": {"completed": 1}, "rejection_investigation": {"completed": 1}, "strategy_reassessment": {"completed": 24}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"lifecycle_recovery": 8, "minimal_coaching": 1, "strategy_reassessment": 21}` |
| off_line strategic request outcomes | `{"lifecycle_recovery": {"completed": 8}, "minimal_coaching": {"completed": 1}, "strategy_reassessment": {"completed": 21}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| V889R04-20261205T015356Z_r01/asteroid_capitalist | 9.994209 | 10.001118 | `{"rgb_color_analysis": 10.001022}` | 0.058354 | 0 | `{"rgb_color_analysis": 0}` |
| V889R04-20261205T015356Z_r01/blarglike | 11.32417 | 11.301336 | `{"rgb_color_analysis": 11.302886}` | 0.055321 | 0 | `{"rgb_color_analysis": 0}` |
| V889R04-20261205T015356Z_r01/cavebots | 11.418703 | 11.514039 | `{"rgb_color_analysis": 11.514266}` | 0.053055 | 0 | `{"rgb_color_analysis": 0}` |
| V889R04-20261205T015356Z_r01/off_line | 20.002686 | 19.998264 | `{"rgb_color_analysis": 19.167381}` | 0.038801 | 0 | `{"rgb_color_analysis": 245}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| V889R04-20261205T015356Z_r01/asteroid_capitalist | 0.09333333333333334 | 0.09333333333333334 | 0.0 | 0.0 |
| V889R04-20261205T015356Z_r01/blarglike | 0.09666666666666666 | 0.09666666666666666 | 0.0 | 0.0 |
| V889R04-20261205T015356Z_r01/cavebots | 0.09333333333333334 | 0.09333333333333334 | 0.0 | 0.0 |
| V889R04-20261205T015356Z_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 0.0 | 0.0 |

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

- Total: `135.768 MiB` (142363433 bytes)
- Bytes by category: `{"other": 2352, "recording": 0, "run_metadata": 14329708, "screenshots": 41605036, "trace": 86426337}`
- Instrumentation total / mean per decision: `1.991144 s` / `0.332079 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E03 | 300.0 | 300.0 | historical_context | False | 0.058870308075597386 | 0.009375308299420404 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.1007103836249822 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
