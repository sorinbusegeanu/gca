# Benchmark Report

## Configuration

- Validity: **valid**
- Version / run: `V8.8.9` / `20261205_1452`
- Scope: `standard_four_game`
- Games / duration / runs / seed / headless: `['asteroid_capitalist', 'blarglike', 'cavebots', 'off_line']` / `300.0s` / `1` / `67` / `True`
- Execution profile: `V8.1` / `v8.1b-coaching`
- Artifact profile: `lean`
- Model: `gpt-6-luna` / `medium`; backend `codex_cli`
- Source revision: `25dec4650d9ad7d873903021d784f268893e313b`

## Scores

| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | complete | 110.0 | 0.019097222222222224 | 300.0 | 25 | 0 | 0 |
| blarglike | complete | 2.0 | 0.0011098779134295228 | 300.0 | 20 | 0 | 0 |
| cavebots | complete | 112.0 | 0.18666666666666668 | 300.0 | 25 | 0 | 0 |
| off_line | complete | 53.0 | 0.0678617157490397 | 300.0 | 31 | 0 | 0 |

## Repeated-run score distributions

Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.

| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |
|---|---|---:|---:|---:|---:|---:|---:|
| Aggregate | normalized | 1 | 0.06868387063783953 | 0.06868387063783953 | 0.06868387063783953 | 0.06868387063783953 | None |
| asteroid_capitalist | raw_score | 1 | 110.0 | 110.0 | 110.0 | 110.0 | None |
| asteroid_capitalist | normalized_score | 1 | 0.019097222222222224 | 0.019097222222222224 | 0.019097222222222224 | 0.019097222222222224 | None |
| blarglike | raw_score | 1 | 2.0 | 2.0 | 2.0 | 2.0 | None |
| blarglike | normalized_score | 1 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | 0.0011098779134295228 | None |
| cavebots | raw_score | 1 | 112.0 | 112.0 | 112.0 | 112.0 | None |
| cavebots | normalized_score | 1 | 0.18666666666666668 | 0.18666666666666668 | 0.18666666666666668 | 0.18666666666666668 | None |
| off_line | raw_score | 1 | 53.0 | 53.0 | 53.0 | 53.0 | None |
| off_line | normalized_score | 1 | 0.0678617157490397 | 0.0678617157490397 | 0.0678617157490397 | 0.0678617157490397 | None |

## Visual lifecycle and action execution

### asteroid_capitalist
- lifecycle_state_seconds: `{"active": 275.59990000000005, "loading": 0.2, "uncertain": 23.799100000000003}`
- lifecycle_state_percent: `{"active": 91.99, "loading": 0.07, "uncertain": 7.94}`
- lifecycle_transitions: `4`
- active_gameplay_s: `275.59990000000005`
- lifecycle_owned_s: `0.2`
- longest_lifecycle_without_input_s: `0.2`
- cpu_suppressed_by_lifecycle: `0`
- recovery: `{"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `24.2005`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `3`
- score_resets: `[{"from": 70.0, "time_s": 152.726, "to": 0.0}, {"from": 110.0, "time_s": 224.473, "to": 0.0}, {"from": 20.0, "time_s": 291.253, "to": 0.0}]`
- score_gained_per_active_second: `0.0`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1560`
- held_input_control_s: `75.9710249999998`
- dispatch_rate_hz: `5.206959969826333`
- dispatched_actions: `619`
- completed_actions: `619`
- cancelled_actions: `0`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### blarglike
- lifecycle_state_seconds: `{"title": 1.4005999999999998, "uncertain": 298.2002}`
- lifecycle_state_percent: `{"title": 0.47, "uncertain": 99.53}`
- lifecycle_transitions: `2`
- active_gameplay_s: `0`
- lifecycle_owned_s: `1.4005999999999998`
- longest_lifecycle_without_input_s: `0.9988`
- cpu_suppressed_by_lifecycle: `1`
- recovery: `{"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `N/A`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `6`
- score_resets: `[{"from": 1.0, "time_s": 36.304, "to": 0.0}, {"from": 1.0, "time_s": 70.597, "to": 0.0}, {"from": 1.0, "time_s": 118.169, "to": 0.0}, {"from": 1.0, "time_s": 183.312, "to": 0.0}, {"from": 1.0, "time_s": 213.762, "to": 0.0}, {"from": 1.0, "time_s": 271.282, "to": 0.0}]`
- score_gained_per_active_second: `N/A`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1509`
- held_input_control_s: `46.590189000000535`
- dispatch_rate_hz: `5.036702171689796`
- dispatched_actions: `754`
- completed_actions: `760`
- cancelled_actions: `3`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### cavebots
- lifecycle_state_seconds: `{"active": 218.00119999999998, "title": 14.196499999999958, "uncertain": 67.40300000000006}`
- lifecycle_state_percent: `{"active": 72.76, "title": 4.74, "uncertain": 22.5}`
- lifecycle_transitions: `25`
- active_gameplay_s: `218.00119999999998`
- lifecycle_owned_s: `13.997199999999964`
- longest_lifecycle_without_input_s: `0.8007999999999811`
- cpu_suppressed_by_lifecycle: `10`
- recovery: `{"confirmed_lifecycle_dispatches": 10, "failed_lifecycle_dispatches": 0, "ownership_timeouts": 1, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_latency_s": [1.3436098013189621, 1.123478570370935], "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 10, "successful_transitions": 2}`
- recognized_signatures: `0`
- action_rejections: `0`
- time_to_first_active_s: `3.0008`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `1`
- score_resets: `[{"from": 112.0, "time_s": 259.467, "to": 0.0}]`
- score_gained_per_active_second: `0.18348522852167787`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `1156`
- held_input_control_s: `151.12007699999995`
- dispatch_rate_hz: `3.858468955513121`
- dispatched_actions: `455`
- completed_actions: `460`
- cancelled_actions: `5`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`

### off_line
- lifecycle_state_seconds: `{"active": 27.998900000000077, "recovery_exhausted": 137.60450000000003, "title": 133.99659999999986}`
- lifecycle_state_percent: `{"active": 9.35, "recovery_exhausted": 45.93, "title": 44.73}`
- lifecycle_transitions: `71`
- active_gameplay_s: `27.998900000000077`
- lifecycle_owned_s: `131.9950999999999`
- longest_lifecycle_without_input_s: `1.2011000000000003`
- cpu_suppressed_by_lifecycle: `97`
- recovery: `{"confirmed_lifecycle_dispatches": 98, "failed_lifecycle_dispatches": 3, "ownership_timeouts": 1, "recovery_exhaustions": 28, "recovery_failures": 28, "recovery_latency_s": [1.5571852006250992, 0.35384894016897306, 0.3529903982998803, 0.5499522768659517, 0.9501999251078814, 0.15097483719000593, 0.15021144493948668, 0.15085816633654758], "recovery_program_attempts": 1, "restart_attempts": 0, "start_attempts": 98, "successful_transitions": 8}`
- recognized_signatures: `18`
- action_rejections: `0`
- time_to_first_active_s: `186.2007`
- death_count: `0`
- restart_latency_mean_s: `N/A`
- restart_count: `0`
- score_reset_count: `34`
- score_resets: `[{"from": 35.0, "time_s": 8.027, "to": 1.0}, {"from": 32.0, "time_s": 16.048, "to": 3.0}, {"from": 32.0, "time_s": 24.066, "to": 5.0}, {"from": 53.0, "time_s": 35.094, "to": 5.0}, {"from": 25.0, "time_s": 40.107, "to": 2.0}, {"from": 25.0, "time_s": 74.207, "to": 1.0}, {"from": 2.0, "time_s": 78.216, "to": 0.0}, {"from": 1.0, "time_s": 82.225, "to": 0.0}, {"from": 25.0, "time_s": 94.256, "to": 2.0}, {"from": 25.0, "time_s": 109.286, "to": 5.0}, {"from": 35.0, "time_s": 117.303, "to": 5.0}, {"from": 32.0, "time_s": 124.313, "to": 0.0}, {"from": 32.0, "time_s": 132.327, "to": 1.0}, {"from": 32.0, "time_s": 140.343, "to": 3.0}, {"from": 26.0, "time_s": 145.352, "to": 0.0}, {"from": 25.0, "time_s": 151.364, "to": 4.0}, {"from": 25.0, "time_s": 165.391, "to": 3.0}, {"from": 34.0, "time_s": 173.416, "to": 5.0}, {"from": 47.0, "time_s": 182.457, "to": 3.0}, {"from": 26.0, "time_s": 188.467, "to": 2.0}, {"from": 25.0, "time_s": 193.477, "to": 0.0}, {"from": 32.0, "time_s": 201.489, "to": 1.0}, {"from": 25.0, "time_s": 207.501, "to": 5.0}, {"from": 32.0, "time_s": 214.513, "to": 0.0}, {"from": 39.0, "time_s": 222.528, "to": 1.0}, {"from": 32.0, "time_s": 230.542, "to": 3.0}, {"from": 25.0, "time_s": 235.551, "to": 0.0}, {"from": 25.0, "time_s": 257.595, "to": 4.0}, {"from": 8.0, "time_s": 261.6, "to": 4.0}, {"from": 27.0, "time_s": 268.619, "to": 4.0}, {"from": 21.0, "time_s": 273.628, "to": 2.0}, {"from": 21.0, "time_s": 278.638, "to": 0.0}, {"from": 38.0, "time_s": 288.656, "to": 2.0}, {"from": 18.0, "time_s": 296.669, "to": 1.0}]`
- score_gained_per_active_second: `0.07143137766126506`
- objective_rewards_by_execution_type: `{}`
- physical_inputs: `816`
- held_input_control_s: `231.64371999999977`
- dispatch_rate_hz: `2.723631508678238`
- dispatched_actions: `257`
- completed_actions: `273`
- cancelled_actions: `8`
- request_payload_bytes_median: `N/A`
- request_component_bytes_median: `{}`


Official aggregate: **0.06868387063783953**; scoring coverage `{'scored': 4, 'total': 4}`.

## Performance and inference

| Metric | Value |
|---|---|
| latency_s | `{"action_dispatch_latency_s": {"count": 2104, "mean": 0.020758, "p95": 0.044367}, "decision_latency_s": {"count": 5995, "mean": 0.010327, "p95": 0.019863}, "observation_to_action_latency_s": {"count": 2101, "mean": 0.256021, "p95": 0.29661}, "screenshot_capture_latency_s": {"count": 5995, "mean": 0.043355, "p95": 0.080625}}` |
| effective_actions | `2112` |
| effective_actions_per_s | `1.76` |
| model_calls | `101` |
| tokens | `{"completion_tokens": 39707, "prompt_tokens": 1393602, "total_tokens": 1433309}` |
| execution_errors | `0` |
| decision_timeouts | `0` |
| episodes | `4` |
| duration_s | `1200.0` |
| asteroid_capitalist strategic request types | `{"controller_development": 3, "entity_discovery": 3, "indicator_discovery": 5, "mechanics_discovery": 1, "minimal_coaching": 8, "objective_understanding": 1, "strategy_reassessment": 3}` |
| asteroid_capitalist strategic request outcomes | `{"controller_development": {"completed": 3}, "entity_discovery": {"completed": 3}, "indicator_discovery": {"completed": 5}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 8}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}, "unknown": {"cancelled": 1}}` |
| blarglike strategic request types | `{"controller_development": 4, "indicator_discovery": 3, "lifecycle_recovery": 2, "minimal_coaching": 6, "objective_understanding": 1, "strategy_reassessment": 3}` |
| blarglike strategic request outcomes | `{"controller_development": {"completed": 4}, "indicator_discovery": {"completed": 3}, "lifecycle_recovery": {"completed": 2}, "minimal_coaching": {"completed": 6}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}, "unknown": {"cancelled": 1}}` |
| cavebots strategic request types | `{"controller_development": 1, "entity_discovery": 3, "indicator_discovery": 5, "lifecycle_recovery": 3, "mechanics_discovery": 1, "minimal_coaching": 7, "objective_understanding": 1, "strategy_reassessment": 3}` |
| cavebots strategic request outcomes | `{"controller_development": {"completed": 1}, "entity_discovery": {"completed": 3}, "indicator_discovery": {"completed": 5}, "lifecycle_recovery": {"completed": 3}, "mechanics_discovery": {"completed": 1}, "minimal_coaching": {"completed": 7}, "objective_understanding": {"completed": 1}, "strategy_reassessment": {"completed": 3}, "unknown": {"cancelled": 1}}` |
| off_line strategic request types | `{"indicator_discovery": 1, "lifecycle_recovery": 24, "minimal_coaching": 4, "objective_understanding": 1}` |
| off_line strategic request outcomes | `{"indicator_discovery": {"completed": 1}, "lifecycle_recovery": {"completed": 24}, "minimal_coaching": {"completed": 4}, "objective_understanding": {"completed": 1}, "unknown": {"cancelled": 1}}` |

## Visual processing throughput

| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |
|---|---:|---:|---|---:|---:|---|
| 20261205_1452_r01/asteroid_capitalist | 19.902812 | 19.894001 | `{"rgb_color_analysis": 17.528171}` | 0.05143 | 0 | `{"rgb_color_analysis": 703}` |
| 20261205_1452_r01/blarglike | 19.432993 | 19.430696 | `{"rgb_color_analysis": 17.346596}` | 0.043595 | 0 | `{"rgb_color_analysis": 622}` |
| 20261205_1452_r01/cavebots | 19.56208 | 19.581493 | `{"rgb_color_analysis": 17.339481}` | 0.041751 | 0 | `{"rgb_color_analysis": 665}` |
| 20261205_1452_r01/off_line | 19.984987 | 19.990931 | `{"rgb_color_analysis": 19.128221}` | 0.036392 | 0 | `{"rgb_color_analysis": 253}` |

## Inference frequency

| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |
|---|---:|---:|---:|---:|
| 20261205_1452_r01/asteroid_capitalist | 0.08333333333333333 | 0.08333333333333333 | 1.4466666666666668 | 1.4466666666666668 |
| 20261205_1452_r01/blarglike | 0.06666666666666667 | 0.06666666666666667 | 1.3666666666666667 | 1.3666666666666667 |
| 20261205_1452_r01/cavebots | 0.08333333333333333 | 0.08333333333333333 | 1.3166666666666667 | 1.3166666666666667 |
| 20261205_1452_r01/off_line | 0.10333333333333333 | 0.10333333333333333 | 2.216666666666667 | 2.216666666666667 |

## Tactical VLM

Server `preexisting_endpoint`; warm-up `complete`; model `Qwen/Qwen3.5-0.8B`; startup error `none`.
Requests `1904`; valid / invalid / expired / abstained `876` / `1822` / `0` / `0`; errors `1028`.
Latency mean / p95 / p99 `0.419127` / `0.488685` / `0.514205` seconds; recommendation age mean / p95 `0.6508` / `0.839359` seconds.
CPU agreement `0`; accepted / selected / dispatched `871` / `20` / `12`; text / image / output tokens `229041` / `134983` / `106507`.
Proposal kinds `{"action": 78}`; CPU decisions changed by tactical input `13` / `82` (authoritative trace when available); attributed outcomes `{}`.
Abstention reasons `{}`; visual views `{"crop": 1946, "overview": 1904}`; validated visual findings `405`.
Processing latency (mean / p95 / p99 seconds): arbitration_to_dispatch_s 0.266547 / 0.598744 / 0.598744; capture_to_arbitration_s 0.6508 / 0.839359 / 0.888242; capture_to_completion_s 0.552219 / 0.669796 / 0.726777; inference_s 0.406766 / 0.466717 / 0.488131; preprocessing_s 0.016056 / 0.030524 / 0.038078; queue_wait_s 0.088502 / 0.185093 / 0.192033
GPU telemetry available: `True`.

## Artifact and instrumentation footprint

- Total: `174.428 MiB` (182901455 bytes)
- Bytes by category: `{"other": 2348, "recording": 0, "run_metadata": 28915864, "screenshots": 41986821, "trace": 111996422}`
- Instrumentation total / mean per decision: `3.53166 s` / `0.589101 ms/decision`
- Essential trace events dropped: `0`

## Historical comparisons

| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |
|---|---:|---:|---|---:|---:|---:|
| V8.8.9-E01 | 300.0 | 300.0 | incomplete_reference | False | 0.011523687580025609 | 0.05716018305781392 |
| V8.1b | 300.0 | 300.0 | historical_context | False | 0.168956 | -0.10027212936216047 |

Raw evidence publication: `complete`; 10 files published; 0 missing or blocked. See `raw-evidence-manifest.json` for checksums, compression and omissions.
